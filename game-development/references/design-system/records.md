# Offline Design System records

Use `docs/game/design-system.json`. For an older project start with `{"phase":"temporary","rules":[],"excluded":{}}`. Missing records remain open. Regenerate using the [dashboard workflow](../../scripts/usage.md). Open Design System from dashboard.html. Generated HTML is read-only and works without a server.

This partial example intentionally leaves domains open. Replace the sample paths and decisions with project evidence.

```json
{
  "phase": "approved",
  "approval": "Art review A2, HUD layout 3, type pair 1 in docs/game/decisions.md",
  "excluded": {"audio": "Silent installation without speakers or audio output"},
  "rules": [
    {
      "id": "danger.fill", "area": "foundations", "kind": "color",
      "use": "HUD low health, theme.danger",
      "reference": "#CD392A", "current": "#CD392A",
      "reference_media": "reviews/approved-hud.png",
      "current_media": "reviews/low-health.png",
      "observed": "720p, 10 HP, broken shield and value visible",
      "evidence": "reviews/low-health.png", "result": "match"
    },
    {
      "id": "retry", "area": "components", "kind": "button",
      "states": ["default", "focused", "pressed", "disabled"],
      "use": "Failure dialog", "reference": "Double focus ring",
      "current": "Single focus ring", "result": "different",
      "observed": "Gamepad focus after death", "evidence": "reviews/retry.png"
    }
  ]
}
```

- Use stable unique lowercase IDs starting with a letter, then letters, digits, dots or hyphens. Cover foundations, components, art, motion, vfx, audio and writing. Each needs rules or a meaningful exclusion reason grounded in the game scope. Never exclude a required but unfinished feature.
- Use color (#RRGGBB or #RRGGBBAA), spacing (integer px), token (canonical string) or font (local font path plus text for the specimen). Match exact serialized values. Use sample for descriptions, art, motion, VFX, audio or copy. Attach local image, audio or video with reference_media and current_media. Paths are project-relative. Optional asset points to the verified source key in review.json.
- Interactive kinds are button with states from default, focused, pressed, selected, disabled, locked, pending and error, meter with a 0–100 slider, and cooldown with ms from 1 to 60000. These neutral demos help inspect behavior. Verify actual styling, timing and bindings in the game.
- Set approved only after existing decisions are available. Keep approval stable. Put rule-specific decision references in use or a separate decision string. Import or transcribe current from the game after changes. The generator does not inspect engine internals or judge image or sound similarity.
- Record observed conditions, result (match or different) and a nonempty local evidence file per check. For a deliberate deviation record exception (owner decision reference) and reason including scope. A changed deviation requires fresh approval before signing off.
- After checking the actual build, copy the displayed version hash into that rule's reviewed field and refresh. Never stamp automatically. Changes to rule content, linked file bytes or shared approval invalidate corresponding stamps. Use separate evidence files for independent checks. Update changed records, remove obsolete stamps and retain unrelated ones. A hash tracks evidence freshness and cannot prove human approval.
- The checklist derives design.* rows automatically. Missing, temporary, stale and unreviewed entries stay open. Filter Open only to find affected items. Fix invalid records first. Do not edit generated pages or use manual checklist overrides.
