"""Stock analysis calculations. Rates are decimals. Amounts must share a scale."""
import argparse
import json
import math
import sys
from statistics import mean


def numbers(*values):
    if any(type(v) not in (float, int) or not math.isfinite(v) for v in values):
        raise ValueError("Expected finite numeric inputs")


def financials(profit, equity_start, equity_end, operating_cash, capex):
    numbers(profit, equity_start, equity_end, operating_cash, capex)
    if capex < 0:
        raise ValueError("Enter capex as a positive outlay")
    roe = None if min(equity_start, equity_end) <= 0 else 2 * profit / (equity_start + equity_end)
    return {"roe": roe, "fcf": operating_cash - capex}


def dcf(fcff, years, wacc, terminal_growth, deductions, shares, growth):
    numbers(fcff, wacc, terminal_growth, deductions, shares, growth)
    if type(years) is not int or not 1 <= years <= 100:
        raise ValueError("Use 1–100 whole forecast years")
    if min(fcff, shares) <= 0 or not -1 < terminal_growth < wacc or growth <= -1:
        raise ValueError("Require positive FCFF and shares, growth > -1 and -1 < terminal growth < WACC")
    discounted = fcff
    explicit = 0
    for _ in range(years):
        discounted *= (1 + growth) / (1 + wacc)
        explicit += discounted
    terminal = discounted * (1 + terminal_growth) / (wacc - terminal_growth)
    enterprise = explicit + terminal
    price = (enterprise - deductions) / shares
    numbers(enterprise, price)
    if enterprise <= 0:
        raise ValueError("Unrepresentable enterprise value")
    return {"price": price, "enterprise": enterprise, "terminal_share": terminal / enterprise}


def reverse(fcff, years, wacc, terminal_growth, deductions, shares, price):
    numbers(price)
    if price <= 0:
        raise ValueError("Require a positive observed price")
    def estimate(rate):
        return dcf(fcff, years, wacc, terminal_growth, deductions, shares, rate)

    lo, hi = -0.99, 1.0
    if not estimate(lo)["price"] <= price <= estimate(hi)["price"]:
        raise ValueError("No implied growth within the search range [-99%, 100%]")
    for _ in range(80):
        mid = (lo + hi) / 2
        if estimate(mid)["price"] < price:
            lo = mid
        else:
            hi = mid
    result = estimate(mid)
    if not math.isclose(result["price"], price, rel_tol=1e-8):
        raise ValueError("Unstable inversion")
    return dict(result, implied_fcff_growth=mid)


def targets(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Supply a nonempty list of matured forecasts")
    errors, baseline, touches = [], [], []
    for row in rows:
        target, final, initial = row["target"], row["final"], row["initial"]
        numbers(target, final, initial)
        if min(target, final, initial) <= 0:
            raise ValueError("Handle nonpositive prices separately, including total losses")
        errors.append((target - final) / final)
        baseline.append(abs(initial - final) / final)
        high, low = row.get("high"), row.get("low")
        if high is None or low is None or target == initial:
            continue
        numbers(high, low)
        if not 0 <= low <= final <= high:
            raise ValueError("Price range must include the final close")
        touches.append(high >= target if target > initial else low <= target)
    return {"n": len(rows), "mape": mean(map(abs, errors)), "bias": mean(errors),
            "unchanged_mape": mean(baseline), "touch_n": len(touches),
            "touch_rate": mean(touches) if touches else None}


def threshold(price, upside, downside, required_return=0):
    """Two terminal prices at the same horizon, without distributions."""
    numbers(price, upside, downside, required_return)
    if price <= 0 or not 0 <= downside < upside or required_return <= -1:
        raise ValueError("Require positive price, 0 <= downside < upside and return > -1")
    p = (price * (1 + required_return) - downside) / (upside - downside)
    return {"break_even": p if 0 <= p <= 1 else None,
            "status": "below_range" if p < 0 else "above_range" if p > 1 else "in_range"}


def funding(cash, monthly_burn, shares, gross_raise, issue_price, reserve=0, fees=0):
    """Static burn sensitivity with an immediate primary equity issue."""
    numbers(cash, monthly_burn, shares, gross_raise, issue_price, reserve, fees)
    if min(monthly_burn, shares, issue_price) <= 0 or min(cash, gross_raise, reserve) < 0:
        raise ValueError("Check cash, reserve, burn, shares, proceeds and issue price")
    if not 0 <= fees < 1:
        raise ValueError("Use proportional fees in [0, 1)")
    net = gross_raise * (1 - fees)
    new = gross_raise / issue_price
    return {"months_before": max(0, cash - reserve) / monthly_burn,
            "months_after": max(0, cash + net - reserve) / monthly_burn,
            "net_proceeds": net, "new_shares": new,
            "post_shares": shares + new, "ownership_dilution": new / (shares + new)}


if __name__ == "__main__":
    actions = {f.__name__: f for f in (financials, dcf, reverse, targets, threshold, funding)}
    parser = argparse.ArgumentParser(description=__doc__,
        epilog="Read a JSON object from stdin. For targets use an object with a rows array.")
    parser.add_argument("action", choices=actions)
    try:
        result = actions[parser.parse_args().action](**json.load(sys.stdin))
        print(json.dumps(result, allow_nan=False))
    except (ValueError, TypeError, KeyError, OverflowError) as error:
        parser.error(str(error))
