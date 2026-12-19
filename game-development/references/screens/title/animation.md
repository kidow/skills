# Motion and transitions

Storyboard startup, interactive idle, selection, exit and cancellation. Mark first readable frame, first accepted input, focus transfer and scene handoff on a timeline. Keep controls usable while decorative layers finish.

- Make optional intros skippable. A skip must never also start play. Interrupt fades cleanly and consume repeated confirm only once.
- Use coherent motion between logo, menu and focus. Test hover, rapid directional input and returning from a submenu. Keep text steady during parallax and avoid flashes.
- For an attract loop, require inactivity and no pending modal, download choice or active setup. Preserve profile and focus, consume the wake input and reset the timer. Keep demonstration state separate from progression.
- Offer a static or low-motion alternative from first paint. Disable camera sway, flashing particles and automatic pans as needed. Preserve visible focus and action confirmation.
- Transition into gameplay only when the destination is ready. Restore menu interaction on a failed handoff. Capture a complete loop and a skip path on the slowest supported target.
