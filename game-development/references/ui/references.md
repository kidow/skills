# UI reference library

Use these leads with the [existing research process](../screens/research.md). Reopen relevant sources and search for current examples for a new project. Log the actual edition, device, input, observation date and limitations. Compare how players complete the same task. Reuse a principle through original artwork and layout. Do not treat screenshots as proof of hidden behavior or reuse protected assets.

## Combine visual and interaction evidence

Use [the shared screen record](game-ui-database.md) for both dashboard pages. Keep references link-first and document permission before including external previews.

For a new UI direction or major redesign, investigate all three source groups below. Reuse the same evidence log for focused changes and refresh only the affected decisions.

- **Specialist collections.** Search [Game UI Database](https://www.gameuidatabase.com/) and [Interface In Game](https://interfaceingame.com/) by title and player task. Compare actual game screenshots at equivalent states for hierarchy, density, spacing, icon meaning and reserved space. Link the specific example when available.
- **Gameplay and captures.** Check screenshots from the shipped game and watch a gameplay video or recorded walkthrough from before the input through the resulting state. Note the timestamp, platform and visible input cues. Look for focus changes, interruption, dismissal and recovery. Verify uncertain controls in a playable build or official manual. An edited cut cannot establish transition duration.
- **Developer accounts.** Look for GDC talks, developer interviews, postmortems and production blogs explaining intent, constraints and rejected alternatives. Identify whether the evidence is a session summary, slides or the full talk. Compare stated intent with the shipped version.

For each important recommendation, connect the visual evidence to the observed interaction and any documented rationale. Record which details remain inferred. If a collection is inaccessible, use another gallery, official captures or timestamped footage and name the gap. Never count a blocked page as reviewed or duplicate captures as independent evidence.

## Design rationale

Establish a baseline from same-genre games on the target platform first. For each important UI decision, compare a relevant solution from another genre when available. For example, compare an RPG item tooltip with a management game's production tooltip to see how each separates immediate effects from detailed calculations. Check whether the same approach works with the target input, available space and time pressure. Record gaps when direct peers are scarce.

- [Dead Space UI evolution, GDC](https://www.gdcvault.com/play/1018819/contactUs) — the session abstract describes the evolution of an in-world interface. Compare how the player receives status when a world object is out of frame.
- [The Division UI, GDC](https://www.gdcvault.com/play/1024026/Lessons-Learned-Creating-UI-for) — the overview links interface production and technology. Identify which elements need a reusable runtime preview or tool support.
- [Factorio quickbar](https://direct.factorio.com/blog/post/fff-278) and [tooltip redesign](https://www.factorio.com/blog/post/fff-318) — production notes on shortcut references and grouped information. Compare empty-slot behavior and the order of dense attributes. Verify current behavior separately.

## Documented game flows

- [FFXIV HUD guide](https://na.finalfantasyxiv.com/uiguide/know/know-hud/hud-name.html) — compare hotbars, status, inventory summary and distinct journal or map destinations. Try an equivalent task using a controller.
- [Monster Hunter Rise map](https://game.capcom.com/manual/MHRISE/en/switch/page/4/1) and [facilities](https://game.capcom.com/manual/MHRISE/en/switch/page/5/3) — investigate generic unknown markers, detailed maps and reusable loadouts. Check the correct platform manual.
- [Diablo IV updates](https://news.blizzard.com/en-gb/article/24266869/diablo-iv-patch-notes-2-6) — use skill-tree search and tooltip fixes as regression leads. Patch notes alone cannot describe a complete flow.
- [God of War Ragnarök](https://www.playstation.com/en-us/games/god-of-war-ragnarok/accessibility/) — examine contrasting HUD backings and orientation assistance. Compare cues on bright and busy backgrounds.
- [The Last of Us Part II](https://www.playstation.com/en-us/games/the-last-of-us-part-ii/accessibility/) — inspect how players find related options and adjust presets individually.

## Evaluation prompts

Use [Xbox multisensory guidance](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103) to review semantic redundancy. See [platform checks](platforms.md) for text, input and device guidance. Confirm current requirements on the target before release.

For each contested choice, write one short comparison in the project record: task, observed solution, counterexample or limitation, proposed adaptation and a test that could change the decision. Example: splitting journal and map targets saves a step on a roomy tracker but creates adjacent tiny targets on a phone. Test a single detail sheet with a visible map action against both paths.
