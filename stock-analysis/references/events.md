# Catalyst, downside and positioning

## Establish timing

Search issuer IR releases and events, recent material filings, latest call Q&A and management interviews, then relevant conference agendas and official registries. Use local names, aliases and program IDs. Check for revisions after guidance. Record the latest search cutoff. Classify each event as 확정 (explicit date), 공식 예고 (window), 추정 (explain evidence) or 미확인. Quote the issuer timezone and convert confirmed times to Korea with the correct date. An empty webcast calendar cannot rule out a press release. Never infer the publication date from a trial completion date, prior cadence or trading activity.

## Remove the expectation

1. Name the driver and distinguish a delay, a narrow failure and a shared-platform failure. Identify surviving assets, avoided costs and spillovers. Include the case where a positive event merely meets expectations.
2. Locate the last unaffected date before the expectation became public. Compare then-and-now equity value and enterprise value with contemporaneous shares, net debt and sector returns. Check intervening financings, splits and other news. If anticipation predates the sample, state that the effect cannot be isolated.
3. Value surviving operations using matched peers and a segment or asset model. Show peer names, dates, stages, multiples and exclusions. Triangulate with the unaffected baseline. Reconcile cash, investments, debt, other claims, wind-down costs and future cash needs once. Divide by scenario-specific diluted shares. Avoid subtracting all liabilities as debt or treating cash per share as a price floor.
4. Show bridge from observed equity value to estimated residual value. Attribute the gap to the catalyst only if other drivers can be separated. If anchors are missing, give a conditional formula or sensitivity and withhold a fair-value range. Never promote arbitrary residual values into a plausible trading range.
5. For comparable same-date success and failure prices U and D, the zero-return threshold is (P − D) / (U − D) at today's price P, excluding distributions. For required return r over that horizon replace P by P × (1+r). Report out-of-range results as infeasible. Do not combine a 12-month analyst target with an immediate crash estimate. This is a conditional break-even threshold, not an observed clinical probability. Use an explicit probability-weighted tree for more than two states.

## Cash and financing

Bridge last reported unrestricted liquidity to the analysis date using verified subsequent events. Label elapsed burn estimates. Separate operating cash flow, capex, milestones and financing. Compare trailing and recent burn with management's plans, adjusting for timing, cost changes and minimum reserves. Show base and stressed monthly paths to the first funding gap. Include only committed funds in the base case. Leave unexplained differences explicit.

Use [metrics.py](../scripts/metrics.py) with action `funding`. Inputs are cash, positive monthly burn, reserve, existing shares, gross raise, issue price and proportional fees. Model the raise at the snapshot. Compare months before and after financing, incremental shares and ownership dilution. Include net proceeds when repricing equity. Model discounts, warrants and later rounds separately. Action `threshold` takes price, upside, downside and optional required_return as a decimal.

## Deep comparisons

- Select comparable successes and failures by stage, event type, market regime and enterprise value before measuring reactions. Show sample, event timestamp, benchmark-adjusted one- and five-session moves, median, dispersion and confounders. Small samples are descriptive.
- Compare dated 13F holdings by quarter-end and disclosure date, or Korean large-holder filings. Adjust share changes for splits. Separate reported long holdings from current trading or short positions. Check Form 4 or local equivalents separately for discretionary insider transactions.
- For liquid options bracketing the event, show quote time, first expiry after the event, near-ATM strike, bid/ask and call plus put midpoints divided by spot. Label this a rough straddle cost through expiry, including unrelated volatility. Skip stale, wide or one-sided quotes. Never infer direction or a pure event probability.
- Cite documented bearish arguments and test them against contrary evidence. Label independently constructed bear cases as hypotheses. Short balances cannot establish trader intent.
