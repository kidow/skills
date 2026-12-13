"""FSC annual summaries by corporate registration number and OpenDART by corp_code."""
import argparse
import os
import re
import time

from statements import amount, delta, emit, fetch

FSC = "https://apis.data.go.kr/1160100/service/GetFinaStatInfoService_V2/getSummFinaStat_V2"
DART = "https://opendart.fss.or.kr/api/fnlttSinglAcntAll.json"
SUMMARY = {"revenue": "enpSaleAmt", "operating_income": "enpBzopPft",
           "net_income": "enpCrtmNpf", "assets": "enpTastAmt",
           "liabilities": "enpTdbtAmt", "equity": "enpTcptAmt"}
TAGS = {"ifrs-full_Revenue": "revenue", "dart_OperatingIncomeLoss": "operating_income",
        "ifrs-full_ProfitLoss": "net_income", "ifrs-full_Assets": "assets",
        "ifrs-full_Liabilities": "liabilities", "ifrs-full_Equity": "equity",
        "ifrs-full_CashAndCashEquivalents": "cash",
        "ifrs-full_CashFlowsFromUsedInOperatingActivities": "operating_cash",
        "ifrs-full_PurchaseOfPropertyPlantAndEquipment": "capex",
        "ifrs-full_PurchaseOfPropertyPlantAndEquipmentClassifiedAsInvestingActivities": "capex"}


def annual(crno, key):
    body = fetch(FSC, dict(serviceKey=key, resultType="json", numOfRows=100,
                           pageNo=1, crno=crno))["response"]
    if body["header"]["resultCode"] != "00":
        raise RuntimeError("FSC response error")
    items = (body["body"].get("items") or {}).get("item", [])
    if isinstance(items, dict):
        items = [items]
    if int(body["body"].get("totalCount", len(items))) > len(items):
        raise RuntimeError("FSC result truncated")
    return [dict(year=r["bizYear"], basis=r["fnclDcd"], date=r.get("basDt"),
                 **{k: amount(r.get(v)) for k, v in SUMMARY.items()}) for r in items]


def report(rows, quarter, previous):
    result = {"instant": {}, "quarter": {}, "cumulative": {}}
    for row in sorted(rows, key=lambda x: x["sj_div"] == "CIS"):
        section = row["sj_div"]
        field = TAGS.get(row["account_id"])
        if not field or section not in ("BS", "IS", "CIS", "CF") or row.get("account_detail") not in ("-", "", None):
            continue
        value = amount(row.get("thstrm_amount"))
        if section == "BS":
            result["instant"][field] = value
            continue
        if field in result["cumulative"]:
            continue
        if section == "CF" or quarter in (1, 4):
            ytd = value
        else:
            ytd = amount(row.get("thstrm_add_amount"))
        result["cumulative"][field] = ytd
        if quarter == 4 or (section == "CF" and quarter > 1):
            value = delta(ytd, previous.get(field))
        result["quarter"][field] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--crno")
    parser.add_argument("--corp-code")
    parser.add_argument("--year", type=int, help="DART fiscal year")
    parser.add_argument("--basis", choices=["CFS", "OFS"], default="CFS")
    args = parser.parse_args()
    if not args.crno and not args.corp_code:
        parser.error("Supply --crno and/or --corp-code")
    if args.crno and not re.fullmatch("[0-9]{13}", args.crno):
        parser.error("Expected 13 digits for crno")
    if args.corp_code and (not re.fullmatch("[0-9]{8}", args.corp_code) or not args.year):
        parser.error("DART requires an 8-digit corp-code and --year")
    data, gaps = {}, []
    if args.crno:
        try:
            data["annual"] = annual(args.crno, os.environ["DATA_GO_KR_KEY"])
            if not data["annual"]:
                gaps.append("FSC: empty")
        except (RuntimeError, KeyError) as exc:
            gaps.append(f"FSC: {exc}")
    if args.corp_code:
        key = os.getenv("DART_API_KEY")
        if not key:
            gaps.append("Missing DART_API_KEY")
        else:
            previous = {}
            for q, code in enumerate(("11013", "11012", "11014", "11011"), 1):
                try:
                    time.sleep(.25)
                    raw = fetch(DART, dict(crtfc_key=key, corp_code=args.corp_code,
                                          bsns_year=args.year, reprt_code=code, fs_div=args.basis))
                    if raw["status"] != "000":
                        raise RuntimeError("DART status " + str(raw["status"]))
                    rows = raw["list"]
                    if not rows or any(r["corp_code"] != args.corp_code for r in rows):
                        raise RuntimeError("Missing or mismatched issuer")
                    currency = {r.get("currency") for r in rows}
                    if currency != {"KRW"}:
                        raise RuntimeError("Check non-KRW or unspecified units manually")
                    result = report(rows, q, previous)
                    if not result["cumulative"]:
                        raise RuntimeError("No recognized flow accounts")
                    data[f"Q{q}"] = dict(receipt=rows[0]["rcept_no"], **result)
                    previous = result["cumulative"]
                except (RuntimeError, KeyError) as exc:
                    gaps.append(f"Q{q}: {exc}")
                    previous = {}
                    if str(exc) != "DART status 013":
                        break
    emit(request=vars(args), currency="KRW", data=data, gaps=gaps)
    if not any(data.values()):
        parser.exit(1)


if __name__ == "__main__":
    main()
