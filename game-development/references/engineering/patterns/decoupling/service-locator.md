# Service Locator

**Use when** — Optional platform services or audio backends need a replaceable implementation across a legacy codebase.

Resolve a narrow service at the boundary. Register it before use, define a safe fallback for optional services and fail visibly for required services. Release on shutdown.

**Simpler alternative and cost** — Prefer explicit parameters when practical. A global registry hides missing dependencies and can leak test or account state.

## Adapt to the project

- Godot — Use a scene service registry only for shared capabilities and clear it on exit.
- Unity — Register interfaces in a bootstrap scope and isolate test providers.
- Web — Pass a per-game service map into the root factory.

## Migration and regression

Wrap one existing provider. Substitute a fake, remove it and reload the session. Confirm missing purchases or saves cannot report success.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Service Locator chapter](https://gameprogrammingpatterns.com/service-locator.html).
