---
name: stock-analysis
description: Analyze individual Korean and US listed stocks by company name or ticker. Use for 종목 분석, 실적, 적정주가, 증권사·투자은행 목표가, or short-, medium- and long-term outlooks. Covers business quality, valuation and public analyst revisions. Excludes crypto and portfolio management.
---

# Individual stock analysis

Respond in Korean by default. A name or ticker is enough. Resolve issuer, exchange, share class, currency and any ADR ratio. Ask only if ambiguity changes the security being analyzed. Do not ask about investing style, holdings, entry price or budget.

For a general request cover all three horizons. For a focused question answer it directly, using the relevant sections below. For target-price requests and full reports always read [Analyst targets](references/targets.md). For fundamentals and full reports also read [Financial analysis](references/fundamentals.md).

## Choose depth without asking

- **Quick** (요약, 핵심만): give a dated snapshot, one line per horizon, the main expectation gap or near-term event, and the strongest risk. Include verified target changes briefly for a general overview. Skip historical panels and scoring.
- **Standard** (default): use the six sections below. Include a peer comparison, evidence for the moat and management record, recent earnings vs expectations, same-period forecast revisions, cross-checks and dated catalysts. Summarize long series by material changes.
- **Deep** (심층, 상세, 정밀): read [Deep research](references/deep.md) and use its expanded order. Run applicable historical, valuation and stress tests. Explain material omissions.

A narrow request overrides report length. Load the relevant Deep module even for a single question about reverse DCF, target accuracy, earnings reactions or forensic checks. Do not fetch unrelated modules. For calculations use [the Python helper](scripts/metrics.py) as described in [Deep research](references/deep.md#calculations).

## Establish a reproducible snapshot

For financial statements, follow [API retrieval](references/retrieval.md) before relying on aggregators. Use the bundled Python 3 scripts independently of any local database. Prefer SEC Company Facts for US issuers, and FSC annual summaries plus OpenDART quarterly reports for Korea. Record the provider, period and any fallback for each material gap.

Read [source checks and completion](references/checks.md) before gathering data. Track access outcomes during retrieval and run its final audit before delivery. For Standard, Deep or a catalyst question read [event and downside analysis](references/events.md). For clinical-stage issuers also read [biotech](references/biotech.md). In Quick mode apply only the checks relevant to the requested claims.

- State the analysis cutoff with market timezone, latest completed trading session, closing price, currency and market cap. Distinguish intraday quotes. Respect historical cutoffs using only information published by then. Record separate dates for filings, estimates, flows and analyst reports.
- Korea: use available pykrx tools, [KRX](https://data.krx.co.kr/), [DART](https://dart.fss.or.kr/), issuer IR and public FnGuide data. Resolve the six-digit ticker separately from the DART corporate code. Verify the quote from price history. Check corrections and preliminary earnings.
- US: use [SEC EDGAR](https://www.sec.gov/edgar/search/), issuer IR, exchange quotes and public research. Match the issuer and filing period. Look for annual, interim and material-event filings including foreign issuer equivalents.
- Inspect available tools first. If a connector or key is missing, use accessible official pages and public secondary sources. Never require pykrx to start. Distinguish missing access, no data, and a verified zero. Link dated evidence beside significant claims. Reconcile discrepancies or show them explicitly.
- Compute with a calculator or code from sourced inputs. Keep units, currencies, split factors, periods and accounting bases consistent. Show important inputs and rounding. Separate reported facts, consensus, assumptions and conclusions.

Cross-check the close, earnings basis and valuation-driving inputs against independent sources where accessible. Syndicated copies count once. When values conflict, check timestamp, currency, share class, adjustments and revisions. Prefer the matching primary record and show any material unresolved difference. Never invent a second source.

## Build the report

In Standard and Deep, identify the largest embedded expectation, show what remains if it fails, and report the next catalyst's date status near the top. Include a dated peer comparison, financing exposure, insider activity and a reconciliation of conflicting estimates. In Deep, add comparable events, institutional filings and option-implied moves where supported. End with coverage and material source limitations. For focused answers include only relevant exceptions.

1. **핵심 판단** — Identify the security and snapshot. Give separate conclusions on business quality and price attractiveness. State the strongest counterargument.
2. **기간별 전망** — Use the table below. For each horizon give direction (긍정 / 중립 / 부정 / 판단 유보), evidence, upside and downside catalysts, a measurable condition that would change the view, and confidence with reason. Explain divergent horizons. Do not use neutral for missing evidence.
3. **기업과 실적** — Explain how the firm earns money, segment exposure, peer positioning, financial trends, earnings quality and the main risks. Show the most decision-relevant figures and next reporting date if confirmed.
4. **투자은행·증권사 목표가** — Show dated institution-level revisions, consensus coverage and differences in assumptions. If inaccessible, specify what could be verified.
5. **자체 적정가치** — Present independent downside/base/upside cases and implied returns when supported. Explain differences from analyst targets. Avoid deriving a short-term forecast from a longer-term target.
6. **점검할 변수** — List upcoming events in date order with source, confirmed vs estimated timing, metric to watch and consequence. Include evidence gaps and thesis-breaking thresholds. State that this is public-data analysis for reference, not personalized trading advice.

| Horizon | Examine |
|---|---|
| 단기 · 1개월 이내 | Upcoming disclosures, news, relative strength vs sector/index, adjusted price and volume, 20/60-day averages, RSI or MACD if useful. For Korea compare foreign and institutional net flows over 5/20/60 sessions relative to turnover. Separate short volume share from outstanding short interest and date each. No standalone directional signal. |
| 중기 · 1개월 초과~12개월 | Earnings surprises vs pre-release estimates, revisions to same-period forecasts, margin drivers, order book, industry cycle, sensitivity to rates, FX and input costs. |
| 장기 · 1년 초과~5년 | Market share, durable advantages, reinvestment returns, competitive threats, balance sheet resilience, capital allocation and growth implied by price. |

High confidence requires timely, consistent evidence for the key drivers. Reduce it for stale, conflicting or proxy inputs. Withhold a conclusion when decisive inputs are missing. Never turn a score or analyst rating into an automatic buy or sell instruction.
