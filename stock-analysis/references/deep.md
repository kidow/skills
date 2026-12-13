# Deep research

Use this order for a full report. Keep the first two sections readable on their own. For focused questions use only relevant modules. Retain the snapshot, sourcing and confidence rules in SKILL.md.

1. Executive summary with business quality and price attractiveness separated
2. Three outlooks with confidence and invalidation conditions
3. Business model and segment economics
4. Industry, peers and supply chain
5. Moat and management
6. Financial trends and accounting risks
7. Earnings, revisions and market expectations
8. Institutional targets and historical errors
9. Independent scenarios, reverse DCF and sensitivity
10. Flows and technical context
11. Insider transactions and short interest
12. Catalysts and downside risks
13. Strongest opposing thesis
14. Dated event calendar
15. Scorecard when supported, confidence and gaps
16. Compact source index with dates and links, keeping citations near claims

## Business and reporting checks

- Test pricing power, retention, switching costs, network effects, brand and cost advantage against peer trends. Identify how the moat could erode. Cross-check orders, sell-through and inventories with dated customer, supplier and competitor disclosures. Label inferred relationships and avoid treating a customer's entire capex budget as supplier revenue.
- Compare original management guidance, subsequent revisions and outcomes on identical definitions. Track repeated misses and performance after acquisitions, buybacks and major investments. Separate external shocks from controllable execution.
- Compare receivables and inventory growth with sales, collection days, payment terms, operating cash vs net income, capitalization policy, recurring adjustments, audit findings and restatements. Investigate seasonality or acquisition effects before flagging anomalies. A warning sign alone cannot establish misconduct.
- Test cash dividends against multi-year FCF after necessary reinvestment and a downside scenario. Consider debt maturities and regulatory capital. For financials and REITs use sector-specific resources from [fundamentals](fundamentals.md).

## Expectations and price reactions

Track same-fiscal-period EPS and operating profit estimates now and 1, 3 and 6 months earlier. Keep the provider, accounting basis and currency consistent. Show contributor counts, direction and magnitude. Distinguish rolling forecast changes from genuine revisions. Without archived estimates, mark gaps rather than backfilling today's figures.

For up to eight reported quarters tabulate release time, last pre-release consensus, actual, surprise, next tradable reaction and benchmark-relative move. Use the last unaffected close and first close after publication, respecting local sessions, holidays and after-hours announcements. For intraday releases flag partial exposure. Include a five-session window when helpful. Align split adjustments and benchmark dates. Disclose overlapping events, missing timestamp precision and sample size. Do not attribute the whole move to earnings.

## Target history

Define a lookback, common horizon and cohort before observing outcomes. Include withdrawn and discontinued coverage in the historical inventory, with status. Keep only dated forecasts with explicit maturity and a complete observation window for error calculations. Freeze original forecasts, including later misses. Deduplicate news copies and flag overlapping revisions. Use one predeclared observation per house per comparable window for rankings, e.g. first call each non-overlapping year for 12-month targets.

Use the final trading close on or before maturity on the same share and split basis. Separately test whether the original target was touched after publication through maturity using highs for upside and lows for downside relative to the unaffected close. Exclude pre-publication intraday ranges. Mark touch unknown if the path is incomplete. Track delistings and corporate actions explicitly. Do not silently remove failed issuers.

Report house, period, horizon, eligible count, exclusions, mean absolute percentage error against maturity close, signed bias and touch rate with its own denominator. Benchmark against the unchanged initial price. Avoid ranking sparse, overlapping or mismatched samples. Explain dispersion and selection bias. Historical accuracy is descriptive only.

## Valuation stress tests

For positive normalized FCFF, solve for the constant explicit-period FCFF growth rate consistent with the close. Hold period length, WACC, terminal growth and enterprise-to-equity adjustments fixed. Disclose all inputs, terminal share of value and why assumptions fit. Compare with historical and forecast growth only for the same metric and horizon. To infer sales growth, explicitly model margins, taxes and reinvestment. Never label implied FCFF growth as sales or EPS growth.

Recalculate across defensible low/base/high discount rates and terminal growth rates. Show the sensitivity grid, excluding invalid cells. Where material, separately shock volume, margins, FX or commodity prices using disclosed exposure and hedges. For banks, negative cash flows or unstable transitions, use an appropriate sector model or report why inversion is unreliable.

## Trading and challenge

- Classify insider filings by execution date and disclosure date, open-market purchase/sale, compensation, tax withholding, gifts, exercises or scheduled sales. Compare net discretionary activity with prior holdings. Avoid inferring intent.
- Report dated shares short / float and days to cover (shares short / average daily shares traded over a stated window). Match share units and corporate actions. Consider liquidity, positioning and catalysts together. A high ratio alone cannot predict a squeeze.
- Build the strongest evidence-backed opposing case. Test cyclical peak/trough, structural disruption and the strongest alternative explanation for the apparent discount or premium. State what the market may know, what evidence is missing, and which dated observation would overturn the thesis.
- Calendar columns: date or range, confirmed/estimated, event, source, metric, threshold and affected horizon. Do not infer exact future dates from last year's schedule.

## Calculations

Use Python 3 from the skill directory. Import functions with `from scripts.metrics import ...` in a local calculation or run `python3 scripts/metrics.py --help` for the JSON interface. Supply sourced inputs only. Use decimal rates, same-currency amounts, and matching scales (e.g. millions of currency units and millions of shares). Outputs are decimals unless labeled otherwise. Missing inputs remain unavailable.

- `financials`: annual or TTM owner profit, beginning and ending owner equity, operating cash flow and positive capex outlay. Returns ROE and FCF.
- `dcf` and `reverse`: normalized base FCFF, explicit years, WACC, terminal growth, net deductions (debt plus other claims less excess cash and non-operating assets), diluted shares and growth or price. Assumes year-end flows. Use a separate model for time-varying inputs.
- `targets`: list of eligible observations for one house and horizon. Each row needs target, final close and initial close. Optional high and low must cover the full eligible path. Validate dates, corporate actions and comparability before calculation.
