# Test an alternate choice and recovery

Use the same starting state for all routes. Pin build, device, save fixture, random seed, camera and controls as applicable. Reach the decision through ordinary controls after [targeted setup](targeted.md). Record expected outcomes before playing. Identify the first observable difference by frame, event, tick or turn.

| Route | Door example | Turn-based equivalent |
| --- | --- | --- |
| Intended | Open, cross and close. Count one latch event. | Buy a card. Lose the cost once and gain one card. |
| Alternate | Walk past. Neither camera nor panel should follow. | Inspect and cancel. Keep currency and deck unchanged. |
| Recovery | Walk into the closed panel, back up and open it. | Attempt an unaffordable purchase, earn funds and retry. |

Check input release, repeated activation, reversal and interruption where relevant. Inspect the actual state as well as feedback. Confirm reset and persistence after reopening. For movement compare supported low and high frame rates. A rules test cannot establish collision, readability or audible timing.

For routine edits run only affected paths and keep a short input/result note. At milestones run all three and retain a video or ordered frames. For failures retain the failing path and recovery evidence as soon as available. A single continuous recording may cover several paths with distinct timestamps. Preserve an unedited original and [label its origin](../marketing/capture-provenance.md). If blocked, keep missing checks open and continue independent work. Replace transient successful fixtures rather than accumulating cases.
