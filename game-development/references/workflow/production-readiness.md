# Estimate production from observed work

Use the [representative slice](vertical-slice.md) and existing project records. Set phase production when evaluating the move to full production. Keep earlier observations and include the decision in the existing milestone review.

## Choose a measurement

- **Small game.** A first finished round can demonstrate the whole production path. Set scale to small. Explain in scale_reason why repeat work is limited. In forecast list measured work, remaining tasks, QA, unknowns and confidence. Avoid inventing a second level to satisfy a template.
- **Repeated content.** Follow [Rami Ismail's second-unit exercise](https://ltpf.ramiismail.com/prototypes-and-vertical-slice/). Set scale to repeated. Finish a second distinct, comparable unit using the same tools and acceptance criteria. Compare its hours with the first. Explain setup costs, reuse and unexplained variance. If the second unit is exceptional, select another representative observation before extrapolating. Estimate unlike work, such as bosses or cutscenes, separately.

Example additions to [discovery.json](priority-selection.md#dashboard-record) for a level-based game. The first entry is the existing slice. Count only comparable, unfinished units in remaining.

```json
{
  "scale": "repeated",
  "units": [
    {"name":"Orchard","build":"s1","target":"Desktop browser","hours":12,"observed":"Exit and reset passed.","evidence":"Slice S1 including 7 h setup"},
    {"name":"Footbridge","build":"s2","target":"Desktop browser","hours":5,"observed":"Same route tests passed.","evidence":"Slice S2, reused patrol tooling"}
  ],
  "remaining": 6,
  "forecast": "30 h of level work plus 8–12 h of integration and QA. Boss, platform review and external lead times remain separate. Recheck after two levels."
}
```

The dashboard uses the second unit's measured hours for a rough subtotal. Show the range and its assumptions in forecast. Do not count completed work twice or present effort as a delivery date. Record available capacity, dependencies, platform lead times and rework. Compare against the approved budget. If the plan does not fit, recommend one scope trade-off and wait for the owner's decision. Re-estimate after a representative batch.

Before scaling, review actual player evidence, target run, reproducible workflow, forecast and open blockers. A missing proof, rejected premise or unaffordable plan keeps the relevant work open. Continue independent checks. Preserve existing [release checks](delivery.md).
