# Observer

**Use when** — One confirmed outcome should update unrelated consumers such as a quest, badge and HUD.

Commit state once, then publish the result. Connect listeners for a defined lifetime. Keep notification work small and guard nested callbacks. Treat delivery as synchronous unless explicitly scheduled.

**Simpler alternative and cost** — A direct call is clearer with one known receiver. Hidden order dependencies and duplicate subscription often appear after reload.

## Adapt to the project

- Godot — Connect a scene signal and release subscriptions to longer-lived emitters.
- Unity — Pair event registration with unregistration on the same instance.
- Web — Use EventTarget with scoped cleanup. dispatchEvent invokes listeners synchronously.

## Migration and regression

Extract one HUD listener. Retry a level repeatedly, then score once. Expect one update and no callbacks on destroyed views. Test removing a listener during dispatch.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Observer chapter](https://gameprogrammingpatterns.com/observer.html).
