# Shared component showcase

Build the showcase in the game project. The offline Design System page indexes the live implementation, records evidence and remains useful when the game is closed. Its neutral HTML controls are illustrative only.

## Discover and register

Start as pending. As soon as UI or an effect is reused, build the smallest working gallery and expand it with the game. Only a small game without shared elements can record `{"mode":"excluded","reason":"Single static scene with no reusable UI or effects"}`. Reassess on scope changes. Never use an exclusion to defer unfinished work.

Inventory shared widgets, effects and feedback by tracing actual imports, prefab instances, scene references and theme resources. Compare that list against the showcase registry whenever a shared element is created, renamed, split or removed. Group variants under stable component IDs. Record consumers, implementation paths and the applicable [design rules](records.md). Include one composed pattern to expose integration problems when components interact.

Keep a development-only registry next to the game code. Each entry supplies an ID, real production factory or scene, deterministic fixture, state controls and reset function. Inject fake time, input, locale and data at the boundary. Never copy rendering code, write real saves, issue purchases, grant achievements or send production analytics. On reset or exit, stop timers, particles and audio, detach input handlers and restore focus and time scale.

## Entry points

For web games expose these development routes using the project's router. Keep /dashboard and the offline HTML available independently. Resolve under the existing base path. Use hash routing or an equivalent entry scene where direct routing is unavailable. Preserve established URLs if a route is taken.

| Route under /design-system | Show |
| --- | --- |
| Root | Searchable index, categories, state coverage and links to actual consumers |
| /foundations | Theme roles, type, fallback samples, spacing and icon sizes |
| /components | Shared controls, selectable variants and editable properties. Alias /components here |
| /motion | Play, pause, step, interrupt, repeat and reduced motion |
| /vfx | Repeatable spell or hit with a fixed seed, background and overlap controls |
| /audio | Explicit play, stop, mix and mute with no autoplay |
| /patterns | Assembled HUD, menu, dialogue or other real composition |

Mount only relevant sections. Link directly to a selected component and state where possible. Support reload, back navigation and a safe default for unknown selections. Keep the browser address local. Never start a service merely by generating the dashboard.

## Engine adapters

- React or DOM games can use an existing Storybook setup or a development route importing production components with the same providers and styles.
- Phaser or PixiJS games should instantiate the same factory in an isolated scene or canvas with the game camera, asset loader and scale policy.
- Unity can use an editor picker and a Play Mode scene instantiating production prefabs or UI Toolkit trees. Godot can use an independent test scene instantiating production PackedScenes with the game theme.
- Unreal can use a development map with a widget host and real UMG classes, input contexts and gameplay tags. Other engines can expose an equivalent debug scene with named entries.

## Exercise real behavior

For a health bar, set max HP and current HP, move across the warning threshold, rapidly damage and heal, then reset during interpolation. Check zero, full, overflow, text scaling and muted cues. Compare the same health transition in combat. For a button try pointer hover, held press, controller focus, disabled activation and return from a modal. For a cooldown inject a clock, pause, interrupt and verify a single ready event.

Capture the same state in isolation and in gameplay at a matching resolution. Check long strings, the smallest supported viewport, applicable input methods, reduced motion, contrast and non-color cues. Reuse existing approvals. Fix confirmed differences or follow the approved exception process.

Keep fixtures, sample media and entry code out of shipping dependencies. Inspect the final package manifest or bundle and try the development routes, aliases, maps and shortcuts on the release candidate. A hidden menu alone is insufficient. Record the build and results.

## Dashboard contract

Export or maintain `docs/game/showcase.json` from the development registry. Use project-relative paths to real files. Include the production implementation, fixture, dependencies and theme files affecting each component. Keep the registry and evidence out of release builds.

```json
{
  "mode": "shared",
  "components": [{
    "id": "health-bar",
    "entry": "http://localhost:5173/design-system/components/health-bar",
    "sources": ["src/ui/HealthBar.ts", "dev/HealthBar.fixture.ts"],
    "uses": ["Combat HUD", "Party panel"],
    "states": ["empty", "critical", "recovering", "full"],
    "rules": ["danger.fill"]
  }]
}
```

Use a lowercase ID starting with a letter and containing only letters, digits and hyphens. For native projects replace entry with the exact scene path and selection instructions. Link rules by ID from design-system.json. Refresh the project dashboard after changes. The offline page reads this inventory without scanning engine code or launching the game.

For each displayed showcase ID record the observed result in docs/game/checklist.md after testing. For example, replace the placeholder in `- showcase.health-bar.states | Verified | Replay 7 showed one warning after reset @input:<displayed hash>`. Test implementation, states, layout, input, access and parity separately. For unsupported devices or locales describe what was in scope and what was exercised. Keep untested work open. Parity also requires verified linked rules.

The component hash binds its registry entry, sources and design evidence. Recheck affected entries when those change. For showcase.package use the current quality.json package SHA256 displayed after export. Verify exclusion again on a new candidate. Hashes detect changed inputs, not the quality of a test. Compare the actual production imports, complete registry and package contents before recording success.
