# Adapt layout and input to where the game runs

Build a compact matrix from actual targets. Separate device, viewport, viewing distance and input. A handheld can use touch and a controller. A desktop can be played on a TV. Retain approved visual identity while changing layout and navigation.

| Context | Adaptation | Exercise |
|---|---|---|
| Desktop pointer and keyboard | Inspect on hover or focus, direct shortcuts, resize-safe panels and explicit scroll ownership | Resize while inspecting, remap a key and use keyboard only |
| Console or TV | Read at room distance, clear focus, predictable back, visible action prompts and safe margins | Complete the flow from the couch without a pointer |
| Handheld PC | Preserve actionable text and controller support at native size. Cover on-screen keyboard and glyph switching. | Rename a save, dock, undock and resume |
| Phone or tablet | Account for cutouts, system gestures, thumb reach and finger occlusion. Offer tap alternatives to precision drag. | Open keyboard, interrupt a gesture and return from background |
| Web | Respect canvas focus, browser shortcuts, resizing, fullscreen exit and embedded margins | Tab out and return, exit fullscreen and verify input release |
| Split-screen | Scope prompts, focus, audio ownership and safe areas per player | Two menus open, one device disconnects and the viewport changes |

## Layout recipe

Compute the usable rectangle for each player after system insets. Reserve critical regions for subtitles, primary action and touch controls. Set content-driven transitions from side-by-side panels to stacked or paged views before text clips. Preserve reading order and the focused item. At ultrawide ratios, keep frequently scanned values within a comfortable central region. Test narrow and wide limits with actual expanded translations.

Use the most recent deliberate input to select hints. Ignore analog drift and synthetic pointer motion. Show remapped actions and avoid clearing selection during a device switch. Define behavior for lost controllers, text composition, keyboard dismissal and return focus. Keep [interface settings](../settings/interface.md) reachable when the HUD is hidden.

Recheck [Steam Deck compatibility](https://partner.steamgames.com/doc/steamhardware/compat?l=english), [Apple game controls](https://developer.apple.com/design/human-interface-guidelines/game-controls), [Xbox text display](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101) and [UI navigation](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/112) for relevant targets. Separate published platform criteria from internal usability goals. Record the version, units and conditions for any numeric target.
