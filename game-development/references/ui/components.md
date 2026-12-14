# Component behavior and input

Define one accessible name, role, current value, input action, eligibility rule, feedback and recovery path per interactive element. Keep gameplay bindings inactive under a blocking panel. Handle input once per intended action even when the same press opens the next screen.

| Control | Interaction contract | Failure to test |
|---|---|---|
| Button or icon button | Label the verb and target. Distinguish focus, press and commit. Provide an accessible text equivalent. | Release outside, double confirm, action becomes invalid during press |
| Checkbox or switch | Show current state and whether it applies now or on confirmation | Reopen after cancel and after failed persistence |
| Radio group or segmented choice | Keep one committed value. Distinguish navigation preview from change. | Removed option or no eligible choice |
| Slider or stepper | Show value, units, bounds, step and reset. Offer digital adjustment. | Fast repeat, endpoints, pointer capture lost and rollback |
| Tabs | Mark active tab separately from focus. Restore per-tab position by item ID. | Switching while a request is pending |
| List or grid | Decide wrapping, disabled-item inspection and edge behavior. Scroll focus into view. | Last incomplete row, empty result, removed selection, recycled rows |
| Text input | Handle composition, on-screen keyboard, validation and cancel | Enter during composition, pasted text, keyboard covering action |
| Panel or modal | Set initial focus, back action, input ownership and restoration | Nested cancel, deleted opener and controller disconnect |
| Progress indicator | Pair fill with value or stage. Distinguish unknown duration from zero. | Update out of order, interruption, completion before animation ends |

## Navigation walkthrough

Draw directional neighbors for irregular layouts. Start from a safe action. Trap focus only inside the active modal. When the opener is gone choose the next valid sibling or a stable parent. A disabled item with an important reason needs a reachable explanation. Provide non-drag and non-hover paths. Avoid indefinite hold requirements without an accessible alternative.

Test an entire flow with each supported input, then switch devices mid-action. Validate remapping and held input across transitions. Inspect [dialog behavior](../screens/dialogs.md), [settings persistence](../settings/persistence.md) and [Xbox focus guidance](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/112).
