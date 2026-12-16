# Input verification

Run targeted checks on binding changes. At milestones repeat first launch through gameplay, pause, settings, resume and exit with each supported device alone.

- Automated: assert action IDs, context activation, binding conflicts in overlapping contexts, reserved inputs, mandatory navigation and reset. Probe below, at and above time thresholds. Detect double dispatch across press, repeat and release.
- Physical keyboard: hold two directions, a modifier and the frequent action together. Compare hardware events with engine events and resulting actions. Try another keyboard before blaming game logic. Use a local event display or [DefKey's tester](https://defkey.com/keyboard-tester) with test keys only. Simulated input cannot establish hardware rollover.
- Controller and touch: disconnect mid-hold, switch devices during a modal, reconnect another player, lose focus, cancel a gesture and resume. Verify neutral state, ownership, prompts and safe recovery.
- Persistence: remap, resolve a collision, restart, upgrade and reset one device. Compare tutorial, pause help, settings, gameplay and [visual guides](visualization.md) for the same action. Check localization, long labels, keyboard-only focus and non-color cues.
- Record build, context, device, layout, input sequence, expected and observed result. Keep missing physical coverage unverified. Reuse [targeted testing](../testing/targeted.md) and preserve evidence for failures.
