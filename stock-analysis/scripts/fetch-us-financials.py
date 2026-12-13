"""SEC Company Facts by CIK. Optional single-concept Frames cross-check."""
import argparse
import os
import re
import subprocess
import sys
from datetime import date, timedelta

from statements import delta, emit, fetch

BASE = "https://data.sec.gov/api/xbrl"
TAGS = {
    "revenue": ("RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues",
                "SalesRevenueNet", "RevenueFromContractWithCustomerIncludingAssessedTax"),
    "operating_income": ("OperatingIncomeLoss",),
    "net_income": ("NetIncomeLoss",),
    "operating_cash": ("NetCashProvidedByUsedInOperatingActivities",),
    "capex": ("PaymentsToAcquirePropertyPlantAndEquipment",),
    "assets": ("Assets",), "liabilities": ("Liabilities",),
    "equity": ("StockholdersEquity",),
    "cash": ("CashAndCashEquivalentsAtCarryingValue",),
}


def extract(data, cutoff, years):
    facts = data["facts"]["us-gaap"]
    periods = {}
    for metric, tags in TAGS.items():
        for tag in tags:
            for row in facts.get(tag, {}).get("units", {}).get("USD", []):
                if row["form"].split("/")[0] not in ("10-K", "10-Q") or row["filed"] > cutoff:
                    continue
                start, end = row.get("start"), row["end"]
                if int(end[:4]) < int(cutoff[:4]) - years - 1:
                    continue
                if start:
                    days = (date.fromisoformat(end) - date.fromisoformat(start)).days + 1
                    span = next((i for i in range(1, 5) if abs(days - 91 * i) <= 12), None)
                    if not span:
                        continue
                else:
                    span = 0
                bucket = periods.setdefault((start, end, span), {})
                old = bucket.get(metric)
                if not old or row["filed"] > old["filed"]:
                    bucket[metric] = dict(value=row["val"], tag=tag, filed=row["filed"],
                                          accession=row["accn"])
    result = []
    for (start, end, span), values in sorted(periods.items(), key=lambda p: p[0][1]):
        if int(end[:4]) < int(cutoff[:4]) - years:
            continue
        result.append(dict(start=start, end=end, period=["instant","quarter","6m","9m","annual"][span],
                           fields=values))
        if span < 2:
            continue
        prior = [(e, v) for (s, e, n), v in periods.items()
                 if s == start and n == span - 1 and 78 <= (date.fromisoformat(end) - date.fromisoformat(e)).days <= 103]
        if len(prior) != 1:
            continue
        prev_end, prev = prior[0]
        qstart = (date.fromisoformat(prev_end) + timedelta(days=1)).isoformat()
        direct = periods.get((qstart, end, 1), {})
        derived = {k: delta(v["value"], prev[k]["value"]) for k, v in values.items()
                   if k not in direct and k in prev and v["tag"] == prev[k]["tag"]}
        if derived:
            result.append(dict(start=qstart, end=end, period="quarter_delta",
                               cumulative_ends=[prev_end, end], values=derived))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cik")
    parser.add_argument("--years", type=int, default=5, choices=range(1, 21))
    parser.add_argument("--as-of", type=date.fromisoformat)
    parser.add_argument("--frame", nargs=2, metavar=("TAG", "CY_PERIOD"))
    args = parser.parse_args()
    if not re.fullmatch("[0-9]{1,10}", args.cik):
        parser.error("Expected numeric CIK")
    cik = args.cik.zfill(10)
    agent = os.getenv("SEC_USER_AGENT", "").strip()
    if not agent and sys.platform == "darwin":
        pref = subprocess.run(
            ["/usr/bin/defaults", "read", "com.kidow.stock-analysis", "SEC_USER_AGENT"],
            capture_output=True, text=True, timeout=5,
        )
        if pref.returncode == 0:
            agent = pref.stdout.strip()
    if not agent:
        parser.error("Set SEC_USER_AGENT to your application and contact information")
    if args.frame:
        tag, period = args.frame
        if args.as_of or not re.fullmatch("[A-Za-z0-9]+", tag) or not re.fullmatch(r"CY[0-9]{4}(Q[1-4]I?)?", period):
            parser.error("Use a USD concept and CY period without historical cutoff")
        url = f"{BASE}/frames/us-gaap/{tag}/USD/{period}.json"
        rows = [r for r in fetch(url, agent=agent)["data"] if int(r["cik"]) == int(cik)]
        emit(source=url, cik=cik, rows=rows)
    else:
        url = f"{BASE}/companyfacts/CIK{cik}.json"
        data = fetch(url, agent=agent)
        if int(data["cik"]) != int(cik):
            parser.error("Issuer mismatch")
        rows = extract(data, str(args.as_of or date.today()), args.years)
        emit(source=url, cik=cik, issuer=data["entityName"], currency="USD", rows=rows)
    if not rows:
        parser.exit(1, "No matching facts. Check filing or taxonomy.\n")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, KeyError) as exc:
        raise SystemExit(f"SEC lookup failed: {exc}") from None
