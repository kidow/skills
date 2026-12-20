# Prove one path at target quality

[Rami Ismail on prototypes and vertical slices](https://ltpf.ramiismail.com/prototypes-and-vertical-slice/) separates the decision to pursue an idea from proving the team can produce it. Use an owner-tested loop as the starting point. Keep prototype code only where it survives review.

Pick one representative path that exercises costly dependencies. For the orchard, include a readable approach, a guard encounter, detection, restart and a successful exit. A menu mockup alone cannot prove that path. For a small arcade game, one polished round including retry may be the whole slice.

1. Define acceptance using approved art, sound, controls, UI, performance and target hardware. Include persistence, accessibility, connectivity or localization where the game depends on them.
2. Build one real unit from authoring through import and testing. Record setup, content work, integration and rework separately. Note dependencies on special hardware, external approvals or paid services.
3. [Export](../delivery/builds.md) and play the packaged path on target. Compare the result with the prototype's core experience. Check failure and recovery. If a required device is absent, preserve alternate results and leave the target run open.
4. Confirm the repeatable process and the [production estimate](production-readiness.md). Revisit expensive dependencies or a lost gameplay signal before producing additional content. Keep scope changes under owner control.

Set phase slice in [discovery.json](priority-selection.md#dashboard-record). Keep the earlier fields and add units, with a first entry like the following. Hours are observed person-hours for this unit including its stated setup. A missing run can remain outside units until measured.

```json
{
  "units": [
    {"name":"Orchard","build":"s1","target":"Desktop browser","hours":12,"observed":"Reached the exit and recovered after capture on the target device.","evidence":"Slice S1, including 7 h of pipeline setup"}
  ]
}
```

A slice measures production feasibility. It grants no release or publication approval.
