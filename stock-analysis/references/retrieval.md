# Financial statements by API

Run from the skill directory with Python 3.9+ and the standard library. Use context-mode or a local JSON parser to select needed fields. Verify the security and issuer identifiers against official records first. Examples are for Absci and Samsung Electronics respectively. Replace all IDs and dates together. Never read credentials from unrelated projects, include them in arguments or log authenticated URLs. Use only environment variables supplied for this task. Missing credentials are a reason to switch sources.

## United States

Set SEC_USER_AGENT in the environment with an accurate organization/application and monitored contact. On macOS, if unset, the helper reads the same key from the current user's com.kidow.stock-analysis preferences. Keep contact details outside the repository. Follow [SEC API and fair access guidance](https://www.sec.gov/search-filings/edgar-application-programming-interfaces). No SEC API key is needed.

```sh
python3 scripts/fetch-us-financials.py 0001672688 --years 5
python3 scripts/fetch-us-financials.py 0001672688 --as-of 2026-11-12
python3 scripts/fetch-us-financials.py 0001672688 --frame NetIncomeLoss CY2025
```

1. Use Company Facts for one CIK. Output contains selected consolidated US-GAAP USD concepts from 10-K and 10-Q filings and amendments. For each exact period the latest filing by cutoff wins, with alias order breaking same-day ties. Review changes in tags, scope and revisions. For intraday cutoffs check acceptance times separately. Retain accession numbers.
2. Group by actual start/end dates. Combine direct quarter fields with missing fields from quarter_delta for the same interval. Deltas require a matching concept and fiscal start. Check both parent facts for restatements. Never add YTD or instant values to quarterly flows. Check unusual fiscal calendars manually.
3. For a missing USD concept, use Frames only as a targeted check when SEC access is available. Verify CIK and actual period dates. Calendar frames can differ from fiscal years. For balance sheets use an instant such as CY2025Q4I. Frames cannot reproduce historical cutoffs.
4. On refusal or rate limits stop requests to that endpoint. Use accessible EDGAR filing tables or issuer IR. Inspect original lines when a custom tag, missing revenue, foreign taxonomy, 20-F, 6-K or transition period is involved. Check scale: Absci's [2025 10-K](https://www.sec.gov/Archives/edgar/data/1672688/000167268826000068/absi-20251231.htm) reports partner revenue of 2,800 in thousands, or USD 2,800,000. An absent tag never implies zero.

## Korea

Use DATA_GO_KR_KEY (decoded public data service key) for the FSC corporate financial information V2 summary and DART_API_KEY for [OpenDART single-company statements](https://opendart.fss.or.kr/guide/detail.do?apiGrpCd=DS003&apiId=2019020). Supply either path alone or both when identifiers match. A six-digit stock ticker is neither identifier.

```sh
python3 scripts/fetch-kr-financials.py --crno 1301110006246
python3 scripts/fetch-kr-financials.py --corp-code 00126380 --year 2025 --basis CFS
```

- FSC returns historical annual rows by 13-digit registration number. Keep consolidated (110) and separate (120) records distinct. Check issuer and basis before comparing. Use OpenDART for missing annual fields and quarterly details.
- For each required fiscal year use the eight-digit DART code. Request enough years to span eight available quarters. Default to CFS. If only OFS exists, rerun explicitly and label it. Use receipt IDs to link filings. For historical dates inspect the version available at the cutoff. Neither current provider guarantees a point-in-time archive.
- Read gaps even on success. Status 013 indicates unavailable data for that report. Verify timing before assuming it has not been filed. Check filing tables for missing aliases, sign of capex, units or revisions. BS is a snapshot, interim income uses current quarter and cumulative columns, CF is cumulative. Q4 flows are annual less nine months. Missing predecessors leave derived values unknown.
- If neither API is accessible, use original DART filings and IR, then secondary providers with source limitations. Never mix KRW, thousands and millions.
