# Pause, interruption and return

## Decide the scope

Start with [current comparable games](research.md). Search for actual in-game menus in the same genre, mode and target platform. Use the [examples](pause/genre.md) as leads. Compare action order, visual layout, input, time behavior and exit consequences. Identify what is documented, what is observed and what remains unknown. Record sources, dates and reasons for adopting or excluding patterns in the [screen inventory](index.md).

Propose the menu on a representative gameplay frame. With approved [UI](../production/screens.md) and [typography](../typography/selection.md), choose the layout and routine actions directly. Ask one question at a time only for conflicts or consequential unresolved choices. Preserve existing approvals. If visual direction is still open, follow the normal design process.

## Set the clock policy

Preserve established rules. For ordinary single-player play, stop gameplay simulation and gameplay timers by default. For online, idle, timed competition and other exceptions, follow the existing mode rules. Ask the owner about any unresolved exception before implementing the affected behavior. State clearly what continues.

Decide which simulation ticks, timers, audio buses, network events and inputs continue for each overlay. In shared play make ongoing action obvious. Keep navigation alive when simulation time stops. Restore prior state when nested overlays close.

Expose Resume, controls, settings, retry and return as relevant. Show the last safe checkpoint and unsaved loss before leaving. Never promise a save until confirmed. Handle app suspension, focus loss and disconnected devices separately.

Test pause during a transition, opening settings then backing out, repeated pause, a held confirmation on resume and a match ending behind the overlay. Restore audio and cursor capture once.

## Select the relevant guides

- [Layout](pause/layout.md) for the live backdrop, hierarchy, safe areas and responsive behavior.
- [Menu items](pause/menu-items.md) for ordering, availability, destructive actions and save status.
- [Genre examples](pause/genre.md) for contextual shortcuts and research leads.
- [Interaction](pause/interaction.md) for Escape, nested focus, clock ownership and resuming.
- [Multiplayer](pause/multiplayer.md) when another player or service shares the session.
- [Testing](pause/testing.md) for focused checks and milestone scenarios.
