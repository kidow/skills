# Local multiplayer

Use this [mode](../index.md) for players sharing one machine. Choose shared screen, split views, turn passing or separate personal displays. Add online rules only when remote participants or online services actually share the session.

## First experiment

Start from a cold launch with two real seats. Join using separate inputs, choose identities, interact simultaneously and swap controllers. Walk to opposite boundaries of the playable space, open a personal menu and reconnect a device during an action. Verify which player retains focus, position and progress.

[Overcooked! 2](https://store.steampowered.com/app/728880/Overcooked_2/) supports both couch and online play. Use a task handoff to test whether players can follow each other on one screen before considering a hybrid session.

## Decisions

- Map device, seat, profile, controlled entity and view separately. Define which input claims a seat, how shared keyboard bindings overlap and how duplicate join events, device reassignment and guest departure are handled. Clear held inputs on disconnect.
- Specify global versus seat-owned pause, modal focus, rebind prompts and ready checks. Watch for input leaking through menus or the confirmation button triggering an unrelated action in another view.
- On a shared camera define framing, occlusion, tethering and recovery when players diverge. On split views test HUD safe areas, captions, audio listeners, contrast and frame time with every viewport active. For private information provide a safe reveal flow or a separate device.
- Decide who owns saves, settings, rewards and achievements. Verify that changing guests cannot transfer another profile's progress. For hybrid play define whether a lost connection removes a single remote seat or an entire household.

## Scale and stop conditions

Test the minimum and maximum supported seats with the actual device combinations. Exercise simultaneous opposite actions, rapid leave and rejoin, controller sleep, a remapped device, shared menus and relaunch after saving. Record device-to-seat mappings without persistent account identifiers.

Block sign-off for cross-seat control, inaccessible menus, secret leakage, an unrecoverable camera split or rewards saved to the wrong profile. A single-person input simulation cannot establish that the shared experience is readable or enjoyable.
