# Test a change without accumulating scenarios

## Bound the impact

Trace the changed rule, asset or component to its callers, shared defaults, state writes and player-visible effects. Select a relevant automated assertion, a short running-game check and the closest plausible regression. Reuse existing checks first. Record the scope and reason in the normal [change result](strategy.md).

| Change | Start immediately before | Observe and extend |
|---|---|---|
| One button color | Open the affected screen | Compare normal, focus and disabled states with the approved baseline. For a shared style inspect other consumers against different backgrounds. |
| Shop price | Create a test wallet around the cost | Try one short and exact funds, then verify the displayed price, inventory and remaining balance. |
| Boss transition | Enter the encounter with a fixed seed and health just above the threshold | Cross it through ordinary play. Check retry and that the transition fires once. If entry logic changed, start before the encounter. |
| Offline cap | Inject elapsed time just below, at and above the cap | Reopen twice, confirm the award once and compare with the expected accrual. |

Expand when a shared dependency, schema, input router or global timing changed, a check fails unexpectedly or consumers cannot be bounded. Follow all affected routes and run the relevant subsystem suite. Keep [milestone coverage](release.md) even when focused checks pass.

## Generate state on demand

1. Use the [development environment](../engineering/debugging.md). Allocate a unique disposable run ID, storage namespace, test service scope and controlled clock. Abort setup if isolation cannot be verified. Never fall back to player storage.
2. Start from normal initialization. Accept only supported parameters such as screen, stage, encounter, quest step, level, balance, inventory, seed or elapsed time. Resolve stable content IDs, initialize prerequisites through game rules and reject impossible combinations. Keep deliberate corruption in separate [recovery tests](save-recovery.md).
3. Check the resulting state before sending input. Report a setup failure separately from a game failure. Exercise the action being tested through the normal path. A shortcut to a completed quest cannot verify its completion trigger.
4. Capture necessary evidence before teardown. On success, failure or cancellation stop timers and listeners, restore clocks and overrides, and dispose of this run's temporary saves, items and accounts. On restart reclaim only abandoned test resources with verified ownership and no active run. Never sweep a shared directory.
5. Verify isolation with two runs using different balances. Reset one and check the other remains intact. Start again without overrides and verify normal defaults. Exclude builders, debug routes and fixtures from distributed builds.

## Keep durable coverage small

- Default to transient inputs. Discard routine screenshots, temporary saves and generated state after recording the short result. Preserve [required evidence](strategy.md) separately before cleanup.
- Add a named preset only for repeated, expensive setup. Use a small recipe of overrides over shared defaults. Possible starting points are `fresh`, `early`, `mid`, `late` and `completed`. Create only those actually needed. Do not multiply them by stage, device or difficulty.
- Retain core rule checks and minimal reproducible tests for critical or recurring defects. Prefer a parameterized test with a seed, version and input sequence over a save dump. Preserve sanitized historical fixtures when testing migrations requires the original format.
- Keep failure diagnostics through verified resolution. Then prune redundant raw captures while retaining the issue, proof of the fix, milestone evidence and required release records. Keep the current approved visual baseline and preserve approval history under the [consistency rules](../production/consistency.md).
- At milestones and feature removal, merge duplicate coverage, retire unused presets and update obsolete cases after checking callers and migration obligations. Never drop a distinct failure condition just to reduce the count.
