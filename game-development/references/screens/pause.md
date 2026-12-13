# Pause, interruption and return

Decide which simulation ticks, timers, audio buses, network events and inputs continue for each overlay. In shared play make ongoing action obvious. Keep navigation alive when simulation time stops. Restore prior state when nested overlays close.

Expose Resume, controls, settings, retry and return as relevant. Show the last safe checkpoint and unsaved loss before leaving. Never promise a save until confirmed. Handle app suspension, focus loss and disconnected devices separately.

Test pause during a transition, opening settings then backing out, repeated pause, a held confirmation on resume and a match ending behind the overlay. Restore audio and cursor capture once.
