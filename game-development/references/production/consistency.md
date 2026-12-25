# Maintain a coherent game

## Choose a new game's art direction

When the direction is open, derive four distinct visual treatments from the brief. Render the same character, action and background in each. For games without a character, use the same focal object or board state. Hold camera, composition, aspect ratio, gameplay information and display scale constant. Vary shape language, linework, palette, shading or texture enough to offer four meaningful choices.

Present four actual images in a labeled 2×2 grid (A–D). Keep the individual originals. Ask which direction to use and wait for the owner's choice. If rendering is unavailable, explain what is missing and keep the decision open. Text descriptions alone do not complete this step.

Record the selected image as the visual anchor. Use it to prepare the representative scene and family samples for the initial approval set. Keep the other options out of production references. Do not repeat the comparison for a game with an approved direction unless the owner reopens that decision.

## Establish the reference set

Connect family samples to [cross-gameplay design rules](../design-system/index.md). Keep source reviews in Asset Library and record the interaction or scene where each rule matters.

Link the approved [typography roles](../typography/hierarchy.md) and their actual font files to the selected UI. Check fallback fonts, numeric widths and effects against the approved samples.

For an existing game, inspect any approved references before choosing examples. If approval is missing or the shipped assets conflict, compare existing candidates at matched scale. Include stable IDs, usage frequency, a typical scene and close-ups of outliers. Show what differs, recommend a representative set and wait for the owner's decision before applying it to new work. Popularity alone does not confer approval. Preserve existing assets and list legacy discrepancies separately. Do not silently restyle the backlog.

For an exploratory prototype use explicitly temporary shapes if no art direction exists. Keep them out of the approved set. Before finished art, assemble one representative gameplay frame at target scale with real UI, background, actor and interactive object where applicable. Add one example per actual family, such as portraits, map tiles, icons, controls or effects. Avoid manufacturing categories the project does not need.

Present the scene and labeled samples together, plus a short list of measurable rules and unresolved choices. Ask the owner to approve the initial set. Record the decision, revision and exact files in the project's existing art direction record or docs/game/art-direction.md. Never treat an AI preference, lack of response or a passing automated check as approval. A new family extends the baseline and needs an initial sample decision.

## Make small differences visible

For a persistent visual issue consider the [bounded creative review loop](../workflow/agent-setup.md#bounded-creative-review). Keep the original approval gate and the ability to recover an earlier candidate.

Record approved values or ranges from the samples. Do not invent a tolerance when the reference is exact. Use explicit variants for intentional changes such as night lighting, selected controls or alternate costumes.

| Scope | Compare against the reference |
|---|---|
| Whole frame | Camera projection, horizon, relative scale, focal hierarchy, light direction, contrast and color grading |
| Character | Silhouette, head-to-body ratio, eye spacing, hand proportions, costume seams, accessory side, outline joins and shadow shape |
| Tiles and props | Grid, perspective, edge seams, pivot, material texture, ambient shadow, contact with the floor and collision alignment |
| Icons and UI | Optical size, safe padding, stroke, corner radius, typography, icon weight, highlight angle, shadow offset and every interaction state |
| Animation and effects | Anchor drift, spacing between poses, easing, timing, particle scale, blending, peak brightness and recovery |
| Export | Alpha fringe, palette shifts, filtering, compression, atlas bleed, density variants and appearance on light and dark surfaces |

Lock stable attributes separately from permitted differences. For example, changing a pouch from closed to open can change the flap silhouette but must preserve the clasp, stitching, highlight side, outline and scale. Preserve approved character views and layer sources for subsequent poses. Use the original approved sample every time. Never chain the latest generated sibling as the only reference.

## Review every asset

1. Before editing, identify the family, baseline revision, relevant variants and dependencies. Use existing tokens, brushes, rigs, shaders, export profiles and source assets where available. If generating a variation, supply the approved references and specify only intentional differences. A prompt or seed cannot prove visual agreement.
2. Create a labeled comparison with the approved sample, candidate and nearest siblings at equal scale. Show a native-size view and enlarged detail. Overlay aligned images when geometry should be identical. Use a difference image for invariant pixels only. Compare animated work at matching poses and in motion.
3. Inspect the imported version in an actual representative scene. Include small displays, neighboring assets and alternate states. Check every item in a batch, including frames, disabled states and less prominent props. Log each mismatch by ID, location, expected property, observed value and correction.
4. Automatically correct clear deviations in newly created work and repeat both reviews. For existing assets preserve the original, prepare a separate candidate and show the difference before requesting permission to apply it. Treat uncertain provenance as existing work. A newly discovered file is not necessarily a new creation. Keep the item open if tools, images or runtime evidence are missing. For ambiguity show a focused comparison and ask one question. Never change the reference to make a failing candidate pass.
5. When a rule or sample changes, show the owner the proposed difference and affected families before adopting it. Preserve the previous version. Reopen affected assets, dependent atlases, maps, animations, UI previews and store screenshots. Clear stale evidence only after retesting.

## Cross-system review

When one element changes, follow its stable ID through design, content data, runtime, UI, narrative, localized copy, animation, sound and saves. A collectible renamed in its tooltip must retain its identity in the quest log, inventory, subtitles and saved data. A quieter village scene should agree with environmental lighting, sound and dialogue. Record intentional contrasts and their scope. Recheck affected player paths after each change and at handoff.

## Review record

The agent maintains this record for every project size. Include only relevant domains in one initial owner decision. Present actual samples alongside each other, including a representative gameplay scene, family examples, a short music passage, related effect cues, character lines and UI messages as applicable. Identify missing samples explicitly. Do not infer approval of material the owner could not inspect.

For sound, compare timbre, space, perceived level, motif, onset and loops by listening both alone and in the mix. For dialogue, compare vocabulary, formality, knowledge and intent across speakers and situations. For UI text, compare terminology, action verbs, capitalization and error recovery across screens and locales. Use a fixed glossary for shared names. Keep intentional variations scoped to the applicable character, region or state.

Use [review-sync](../../scripts/usage.md) at intake, after generation, imports or edits, on resume and before delivery. Track sources and runtime exports, including files containing embedded assets. Reopen each affected item when its own file, approved sample, shared rules or dependent evidence changes. Investigate removals and check references before retiring rows. A hash indicates change, never artistic agreement.

Keep the comparison image and a row for each reviewed item. Include the exact approved scene and family sample, rule revision, candidate and variant, detail comparison, in-game capture, outcome, open difference or correction and reviewer. Use Pending, Mismatch, Ambiguous or Verified. Only Verified may advance. Preserve a link to the owner's decision on the baseline so a later session can reuse it.
