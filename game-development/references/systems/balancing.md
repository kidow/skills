# Tuning difficulty or comparing strategies

## Initial balance approval

1. Identify the player decisions and pacing targets. Model only relevant values such as attributes, experience thresholds, prices and reward probabilities. Record formulas, units, starting conditions, rounding and assumptions using the [math guide](../mathematics/models.md).
2. Run the model for novice, typical and expert strategies with comparable starts. For random outcomes record seeds, trial counts, median and spread. Report unfinished runs separately so slow players do not disappear from completion estimates. Check one small case by hand.
3. Render labeled charts for the relevant outcomes: progression over time, estimated clear time by stage, resource income and spending, or difficulty changes. Show units and scenario labels. Mark bottlenecks and explain what the player would experience there. Keep simulated predictions visually distinct from measured playtest data.
4. Present the proposed values, charts, assumptions and trade-offs together. Ask the owner to approve or revise the initial balance. Keep the numbers provisional until approved. If a revision is requested, rerun the affected cases and present the updated comparison.
5. Save the approved version, inputs, reproducible run instructions and charts in the [project records](../templates/records.md). Compare predictions with actual play sessions and investigate discrepancies before tuning.

## Subsequent tuning

- **Balancing** — establish a baseline, change one variable, replay comparable scenarios, and compare results. Label simulated outcomes separately from player feedback.

Record the unit, baseline, desired direction, and acceptable trade-off. Compare novice and expert scenarios using the same starting conditions. Check extreme combinations before keeping a change.
