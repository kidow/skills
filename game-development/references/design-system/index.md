# Game design system

For [OpenFX](../pixel-art/openfx.md) exports, link the approved rule and check palette, grid, native type, states, timing and reusable borders against the target scene. Follow the OpenFX entries to Asset Library and UI Inspector.

For shared symbols, link a components sample to the [icon family workflow](../assets/game-icons.md). Inspect the shared size and state gallery on this page and review individual sources in the Asset Library.

Use this route when the game establishes a visual or feedback language, adds a screen or asset family, or changes an existing convention. Keep the game implementation authoritative. The offline page is a review surface.

## Establish the baseline

Follow [stage boundaries](../workflow/genre-priorities.md). Prototype only the cues needed to judge the core experience. Formal standards and shared-component checks come due at the vertical slice.

1. During discovery, use temporary roles for a representative action, an error and recovery. Include just enough presentation to test the hypothesis. A prototype may proceed with open design checks.
2. For an existing game, compare current scenes and outliers. If no baseline exists, show the owner representative candidates together before adopting one.
3. Reuse the [art samples](../production/consistency.md), [layout choice](../production/screens.md), subsequent four-way font comparison and applicable motion and sound approvals. Consolidate their decision references once. Ask one question only when a direction changes or remains ambiguous.
4. Extract [UI roles](../ui/design-system.md) into the project's existing theme, prefab, resource or style definitions. Map primitive values to semantic roles and shared components. Record the source location and consumers. Prefer a small existing resource over building a framework for a single screen.
5. Maintain [review records](records.md) alongside the implementation. Compare the approved sample and actual capture at matching scale, camera, state and audio mix. New work may be corrected directly. Preserve existing assets and obtain approval before replacing them.

## Derive checks from player actions

| Domain | Specify | Verify in play |
| --- | --- | --- |
| Foundations | Semantic colors, text roles, fallback fonts, spacing, scale, safe area, icon grid | Smallest display, long translations, largest text, contrasting backgrounds and non-color cues |
| UI components | Button, slider, dialog, prompt, HP/XP bar or cooldown. Define applicable states, input ownership and focus return | Switch input mid-action, cancel a modal, lose focus, reach zero and full, double-activate and recover |
| Art direction | Silhouette, proportion, line weight, palette, lighting, pixel density or material response | Compare a family lineup and a crowded scene at gameplay distance |
| Motion | Trigger, anticipation, contact frame, easing, interrupt, recovery and reduced motion | Cancel, pause, resume and replay at low frame rate. Preserve action timing |
| VFX | Telegraph shape, impact, occlusion, persistence and priority | Stack effects over friend and foe. Confirm readable danger with reduced effects |
| Audio | Cue, onset, mix priority, overlap limit, variation and visual equivalent | Listen to isolated and mixed clips. Check repeated triggers, mute and subtitles |
| UX writing | Intent, verb, term, tone, variable limits, failure reason and next action | Compare prompts, settings and recovery messages with actual bindings and localized values |

For example, a low-health warning can bind danger color, a broken shield silhouette, text and a pulse to one gameplay threshold. Test crossing it twice quickly, healing, muted audio and reduced motion. Give independently changing rules separate IDs. A puzzle without combat might instead track invalid placement, undo and completion. Derive the inventory from actual mechanics.

## Maintain consistency

Whenever UI or effects are reused, maintain the [live component showcase](showcase.md) alongside these rules. For a small game without shared elements, document the reason for exclusion and reassess when reuse appears.

On every affected change, trace shared values to consumers, refresh the current values and captures, and repeat affected checks. A changed common token may affect several screens. Keep unrelated evidence. For confirmed drift, show the difference in red and repair the affected item. An intentional variation needs owner approval, rationale and exact scope. Reconfirm if that scope or deviation changes. Keep candidate verification and release approval separate.
