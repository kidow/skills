# Tooltips and inspection

Separate a one-line action hint, a transient definition and a persistent inspection panel. Put information required to avoid a costly mistake next to the action itself. Use [Factorio's tooltip redesign](https://www.factorio.com/blog/post/fff-318) to study grouping of related properties.

1. Lead with identity and action, then current effect, comparison and restrictions. Group stats in a consistent order. Label units, signs, caps and conditional bonuses. Move lore and formulas to optional details.
2. Define pointer dwell, focus behavior, touch inspection and dismissal. Tune delay by observing quick traversal versus deliberate inspection. Support explicit open, pin and close. Avoid making long press or hover the only path.
3. Anchor to the selected item. Try alternate edges within the safe area, then use a sheet if content cannot fit. Keep the trigger and comparison target visible. Do not let a popup chase the pointer or oscillate on hover.
4. Keep transient content nonblocking. Transfer focus only to an explicitly interactive panel and restore it on close. Limit nested definitions and provide a way back.

Test each corner, scrolling, large text, long translations, disappearing items, rapid focus changes and switching between pointer and controller. A late response must never display the previous item's details under a new selection.
