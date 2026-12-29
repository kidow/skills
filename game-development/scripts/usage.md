# Optional local helpers

For a new game run initialization before scaffolding. In an empty root (Git metadata and .DS_Store are ignored), --write creates only AGENTS.md as the project instruction file. Other content triggers suggestion mode for rules. The usual game records still initialize. Follow [project agent setup](../references/workflow/agent-setup.md) when starting from notes or reviewing an existing game. No CLAUDE.md is generated.

The [pixel export checker](../references/pixel-art/validation.md) and [palette scans](#palettes) require Pillow for static PNGs. They never edit art. Without Pillow the dashboard still runs and leaves required PNG scans open. Palette discovery uses a separate explicit helper. Refresh does not contact Lospec.

Use Python 3.9+ with the standard library. Run from the game root with the actual absolute path to this skill in place of SKILL_DIR. Inspect existing records first. The dashboard command writes HTML. Initialization and review-sync write only with --write. Avoid writes during read-only review. Initialization preserves existing files and refuses symlinked record directories.

    python3 SKILL_DIR/scripts/game.py init-project
    python3 SKILL_DIR/scripts/game.py init-project --write
    python3 SKILL_DIR/scripts/game.py check-progress
    python3 SKILL_DIR/scripts/game.py dashboard
    python3 SKILL_DIR/scripts/game.py dashboard --open
    python3 SKILL_DIR/scripts/game.py projects --open
    python3 SKILL_DIR/scripts/game.py audit-project
    python3 SKILL_DIR/scripts/game.py simulate-economy --base 10 --factor 2 --rate 1 --balance 70 --count 3
    python3 SKILL_DIR/scripts/game.py validate-assets assets.json
    python3 SKILL_DIR/scripts/game.py release-check dist/
    python3 SKILL_DIR/scripts/game.py review-sync --write
    python3 SKILL_DIR/scripts/game.py digest docs/game/proof/menu.png

## Change-based tests

Run from the game root. The first command only prints a selection. Without paths, the helper reads staged, unstaged and untracked non-ignored files at the Git root. Use explicit changed paths for committed changes, nested games or non-Git projects. No detected changes is not a pass.

    python3 SKILL_DIR/scripts/game.py test-plan
    python3 SKILL_DIR/scripts/game.py test-plan sprites/player.png
    python3 SKILL_DIR/scripts/game.py test-plan --combat scripts/physics.gd
    python3 SKILL_DIR/scripts/game.py test-plan --runner tools/game-tests scripts/boss.gd
    python3 SKILL_DIR/scripts/game.py test-plan --all --runner tools/game-tests

Use existing test commands where possible. For a new game with runnable tests implement a thin project adapter in its own tooling. Supply --runner only after reviewing that executable and confirming the scope. It receives one positional tier and optionally --combat. The helper invokes it directly, propagates failures and never installs tools. Without an adapter run the equivalent reviewed commands yourself. Record commands, test counts and outcomes. A printed tier or a runner discovering zero tests provides no passing evidence.

| Argument | Adapter responsibility |
|---|---|
| p0 | Boot, start a session, accept input, complete one core action and recover. Add relevant asset or document checks. |
| p1 | Include P0 and broad system regressions. Use for shared code, scenes, rules, imports, configuration and unknown changes. |
| --combat | Include [seeded input-only encounter trials](../references/testing/automated-play.md#combat-coverage). Forward the flag explicitly for indirect dependencies. |
| all | Run every applicable suite including encounter coverage. Request explicitly for major milestones and releases. Report unavailable environments separately. |

The selector treats Markdown, reStructuredText and common still images as P0. Other paths raise the selection to P1. Combat names in gameplay paths add the combat flag. For gameplay-bearing images, atlas layout or shared dependency changes include the affected game paths explicitly. Always add the [targeted check](../references/testing/targeted.md) and the short actual playthrough. Keep long-running platform checks separate where needed.

## Local dashboard

Maintain [Architecture](#architecture) from the actual implementation and tests as each core flow becomes playable.

The first panel shows [what to build next](../references/workflow/priority-selection.md#dashboard-record). New project initialization adds docs/game/discovery.json alongside progress.md. Use the [discovery route](../references/workflow/game-discovery.md) for risk ratings, prototype comparisons and measured forecasts. Existing projects without the record use Next. Refresh after a risk changes, a blocker clears or a milestone advances.

For the Design principles panel maintain optional [principles.json](../references/principles/index.md#dashboard-record). The panel reads quotations and attribution from the selected local guides. Only committed experiments count in the development checklist, audit and release checks.

Maintain [development scope and candidate records](../references/workflow/delivery.md) in docs/game. Use the project dashboard to inspect [content integrity](../references/content/integration.md), [playtest feedback and simulation](../references/mechanics/balance-lab.md), publishing, marketing and service plans. Run the same dashboard command after changing inputs. The agent maintains the files with the project, including for existing games. Missing records stay visible.

After verifying the two launch paths, add one line each to progress.md using the labels "- Play:" and "- Debug:". Supply distinct complete loopback HTTP URLs for web previews or plain instructions for native builds. For example, use "- Play: http://localhost:8000/play/" and "- Debug: http://localhost:8000/dev/" only if these routes actually exist. The dashboard does not start servers, execute commands or enable debugging in a release build. Replace stale URLs with an explanation when previews are unavailable.

The dashboard embeds UTF-8 Markdown documents under docs/game/ recursively. Use topic folders such as narrative, characters, levels, balance and art. Root-level records are grouped by filename. For existing documents elsewhere in the project, maintain an optional docs/game/library.json mapping category names to lists of individual project-relative Markdown paths, for example {"Design":["docs/GDD.md"],"Audio":["sound/cues.md"]}. Never include private credentials or symlinked paths. The snapshot contains the full text of each included document. Keep it private and out of release bundles.

Expand a category and document to read it offline or open the original. Basic headings and preformatted text are supported. Raw HTML and embedded scripts stay inert. Regenerate after additions, edits, moves or deletions. Fix missing explicit paths before regenerating.

After each development task update [progress.md](../references/templates/records.md), including the change, current Stage, Last test and Evidence. Run dashboard once. It synchronizes configured review.json entries before rendering, including pending and removed assets. Both init-project --write and review-sync --write also refresh the dashboard. Unresolved reviews still fail the standalone review command. Rendering never certifies the game. Check the affected section and timestamp. Correct the source records if stale.

## Finding and opening games

- Bookmark ~/.game-development/index.html once. Use projects to create or rebuild this searchable offline list from projects.json. Append --open to launch the default browser. From a game folder, double-click dashboard.html or open docs/game/dashboard.html directly if the shortcut conflicts with another file. The index points directly to the generated page.
- For an explicit request to open this game, run dashboard --open. Refresh an already open tab after regeneration. The skill runs the command at the end of each work unit. External edits appear on the next refresh. Code changes need corresponding progress entries. No HTTP server, CDN, background service or full-disk search is required.
- Registration uses the absolute project directory. The shared local registry stores that path, Project (folder name by default), optional Genre, Stage, UTC snapshot time and refresh status. It does not copy documents or media. Set GAME_DEVELOPMENT_HOME to an absolute private directory outside projects to change the shared location. Use the same value in both agents.
- Pass --local-only to init-project --write or dashboard to remove the entry and persist exclusion in docs/game/.dashboard-private. Use dashboard --register to opt back in. Use projects --forget "/old/game/path" to remove a stale entry after moving a project. Refresh from the new location to register it. A missing location is marked unavailable on index rebuild.
- In Git projects the helper appends scoped generated paths to the repository's local info/exclude. Check git status for previously tracked files or conflicting ignore rules. Exclude both HTML paths and the private marker from distribution independently. Never publish the global registry.
- Snapshots are replaced atomically. If generation fails, check the command error and the last successful timestamp. A failed project refresh is flagged in the index when writable. If only the index fails, open the project snapshot directly and retry after resolving permissions, an interrupted lock or an unrelated file. Preserve unrelated files.

## Discord community

Follow the [community guide](../references/community/index.md). The optional Discord panel reads docs/game/discord.json. A missing file is an undecided project. Omit it until needed. Discord records never count toward the game checklist, audit-project or release-check. A locked panel means no new setup or outward actions. It does not revoke existing access.

Maintain a local snapshot using non-sensitive labels only. Example planning record without approval:

    {
      "phase": "planning",
      "plan": "community-v1",
      "checks": {
        "plan": {"plan":"community-v1","status":"Verified","evidence":"design-review-01"},
        "access": {"plan":"community-v1","status":"Planned"}
      },
      "approvals": {}
    }

Use undecided, deferred, excluded, planning, private, testing, public or archived. For deferral, exclusion or archival include a reason label pointing to the local decision. Keep scope and evidence aliases to 64 ASCII letters, numbers, hyphens, dots or underscores starting with a letter or digit. Store actual authorization privately. Change the plan label when the channel, role or permission design changes. Recheck affected permissions. Do not copy the sample as proof.

Use the normal checklist statuses. Record plan, access, safety, support, onboarding, updates, links and operations in checks. Each Verified row requires the current plan label and an evidence alias. Only updates and links can be N/A with a reason for private use. Public launch requires all eight Verified. Verify the planned link destination privately before posting any live invitation.

For an operating server optionally add as_of (YYYY-MM-DD) and metrics with nonnegative counts for bugs, feedback, drafts and published. Omit unavailable values. Never store private Discord content. Refresh the dashboard after local changes. No live API sync is enabled.

### Read-only action check

After actual owner authorization record only the approved action in approvals. Its key is private, invite, public, post or integration. Its object contains plan, scope (unique operation alias), decision (local owner decision alias) and used (false until performed). Never infer an approval from local status. Keep a separate owner decision for each action. Do not reuse aliases.

    python3 SKILL_DIR/scripts/game.py discord-check private setup-01

Replace the action and scope with the exact authorized pair. The command rechecks the audit, current asset evidence and game checklist before inspecting the optional record. It does not communicate with Discord or authorize an action. Confirm the real owner instruction matches the current target, audience, content and scope. If any dependency is missing, resolve it and check again.

| Action | Additional prerequisites |
| --- | --- |
| private | Planning phase and reviewed design. Only create the private setup and configure approved channels, roles and permissions. |
| invite | Private setup, permissions, safety, support and onboarding verified. |
| public | All eight checks verified and public visibility explicitly approved. |
| post | Access and draft review verified. Distribution must fit the approved audience and destination. |
| integration | Access and safety verified. Check separate authorization for credentials, permissions, destinations and data. |

After the operation confirm actual results, mark the approval used, record evidence and update phase. Never infer completion from an approval. On an ambiguous result reconcile the target before retrying. A failed check blocks only the requested Discord action.

## Player support

The agent maintains docs/game/player-support.json from actual game data. See the [fictional example](../references/templates/player-support.example.json) for the exact English keys. Replace every example with project evidence. Localize display values for the project. Every project dashboard has a private Player Guide preview with available instructions, defaults or an empty state. No standalone guide is generated or published. Other sections appear only when included. Use an empty list for a planned section with no records.

- Set build to a nonempty string matching the Version field in progress.md. Revalidate evidence before changing the recorded build. A different or missing Version warns and displays compatibility results as Unknown.
- For controls use either an inline controls array or a bindings string naming one project-relative JSON file containing that array. Prefer the game's authoritative default action table when compatible. Otherwise maintain a project-specific export step mapping actual default IDs to display rows. Regenerate that export before dashboard refresh. When automation is unavailable, check inline entries against the clean build after each change. Never pass private preferences, save files or raw player profiles.
- Each binding has context, action, device, default and trigger text. Use one row per alternative. Separate simultaneous keys with +. Partial diagrams recognize Keyboard QWERTY, Keyboard AZERTY, Xbox, PlayStation, Switch and Steam Deck. Use English device identifiers and match button labels exactly. Unmapped controls remain visible as text. Diagrams are schematic, not live device tests.
- Compatibility requires target, feature and status. Verified, Partial and Failed need evidence. Partial and Unsupported need notes. Unknown means no confirming result. Evidence should identify the tested build, device, scenario and result.
- Game Data uses target, kind and location with optional sync and recovery text. Use portable templates, never real home directories. Player Guide uses topic and steps plus automatically listed defaults. Known Issues requires id, target, symptom and status. Supply a tested workaround when available. Use the existing bug ID.
- Run dashboard as usual. Check the changed action or support entry in the generated page. Invalid records fail before replacing the previous snapshot. No browser request, external database, user-data scan or engine-specific parser is involved.

## Playable builds and quality

Set Version in progress.md to the current unique build ID. Keep only active issues in quality.json. Preserve resolved cases in the existing regression history or QA tracker with their original proof. A current diagnosis needs a passing retest on the current build. At candidate freeze set current.sha256 to the digest of the tested export.

Maintain docs/game/quality.json with the existing progress and review records. This is a local dashboard input. Never publish it or include secrets. The dashboard displays commands as text. It does not run them, create backups, record videos, contact providers or authorize spending. The agent performs those steps only within the agreed scope.

Use the following shape, replacing all example values with observations. Omit unknown fields and leave the corresponding checks open. Use a unique build identity per candidate. See [recovery](../references/workflow/recovery.md) for retaining just one verified predecessor. For the first build omit previous and supply first_relaunch with the observed clean relaunch result. For large builds use revision and restore with reproducible commands and keep the tested launch command.

    {
      "current": {"build":"b12","launch":"open build/play.html","controls":"Move with arrows, interact with E","result":"Cold launch and reset passed","passed":true},
      "previous": {"build":"b11","revision":"rev11","restore":"make restore-b11","launch":"make play-b11","result":"Replayed in a clean copy","passed":true},
      "start":"Hallway, seed 4, closed door, controller disconnected",
      "divergence":"Tick 30. Only the interact route starts rotation.",
      "intended":{"build":"b12","input":"E, forward","expected":"Cross","observed":"Crossed once","passed":true,"origin":"Live gameplay","timestamp":"00:01","media":["proof/run.mp4"]},
      "alternate":{"build":"b12","input":"Walk past","expected":"No rotation","observed":"Door stayed shut","passed":true,"origin":"Live gameplay","timestamp":"00:08","media":["proof/run.mp4"]},
      "recovery":{"build":"b12","input":"Push, back up, E","expected":"Block then open","observed":"Passed after retry","passed":true,"origin":"Live gameplay","timestamp":"00:15","media":["proof/run.mp4"]},
      "issues":[{"build":"b12","symptom":"Door blocks after opening","cause":"Collider used old pivot","change":"Shared hinge","result":"Crossed from both sides","passed":true,"origin":"Scripted gameplay","media":["proof/before.png","proof/after.png"]}],
      "jobs":[
        {"kind":"local","model":"Earshot 1.0.0","count":4,"accepted":2,"rejected":2},
        {"kind":"local","model":"Mirli Qwen3-TTS Base","count":2,"accepted":1,"rejected":1},
        {"kind":"paid","id":"art-01","model":"Example","count":1,"accepted":0,"rejected":0,"currency":"USD","amount":"0.25","state":"reserved"}
      ]
    }

For ordinary edits keep the input, build and result in progress.md. At a milestone refresh all three [routes](../references/testing/alternative-actions.md) and label each clip as Live gameplay or Scripted gameplay. Include one local MP4, MOV or WebM or at least two distinct ordered images per route. A shared recording can use separate timestamps. Keep before and after in order for [diagnosis](../references/quality/diagnosis.md). Preserve failure evidence and record actual retests. A passed flag describes a run only. The checklist also requires supporting records.

Track [generation costs](../references/production/generation-costs.md) with a local alias per paid request. Count outputs or pending requested outputs. Unselected outputs remain undecided. Use nonnegative decimal strings and uppercase three-letter currency codes. Replace reserved with confirmed on the same ID after settlement, including confirmed zero for no charge. Keep free local runs to model and counts. Open reservations and undecided outputs keep cost verification pending. Update summaries from real work manually or through the agent, then refresh the dashboard.

Use these IDs in checklist.md with the normal status and evidence fields. A structured record alone never marks a check Verified.

| ID | Required evidence |
| --- | --- |
| quality.loop | Current tested launch, controls and outcome for the [first playable](../references/workflow/first-playable.md) |
| quality.recovery | Rehearsed previous build or first clean relaunch |
| quality.routes | Shared start, first divergence, three passing observations for this build |
| quality.feel | Timing and legibility result for a frequent action |
| quality.capture | [Capture source](../references/marketing/capture-provenance.md), playable evidence and observed export quality |
| quality.diagnosis | Symptom, cause, change, comparison and successful retest |
| quality.views | Matched camera or layout comparison where applicable |
| quality.swap | Proxy and final behavior comparison when replacing assets |
| quality.costs | Reviewed generation outcomes and settled amounts |

The first five rows remain required at full audit. Give specific reasons for other exclusions. Recorded issues and generation jobs make their respective checks required. Use source digests for changes to referenced evidence. Review timing, actual media contents, restore viability and claim accuracy separately.

## Title screen

Use [title production](../references/screens/title/index.md). The dashboard renders a Title screen panel and the same checks feed audit-project and release-check. Store local previews in docs/game/title-screen.json using paths relative to the game root. Add only existing files and label every take. Example after selection:

    {
      "mode": "title",
      "concepts": {"A":"proof/a.png", "B":"proof/b.png", "C":"proof/c.png", "D":"proof/d.png"},
      "selected": "B",
      "capture": {"Build 12": "proof/start.webm"},
      "background": {"Dusk": "art/harbor.png"},
      "motion": {"Idle and exit": "proof/start.webm"},
      "audio": {"Theme": "music/title.ogg", "Confirm": "fx/ok.wav"}
    }

Omit selected until the owner picks a design. Use distinct image files for the four concepts. Use a screenshot or video for capture, a still or video for background, a video or animated GIF, APNG or WebP for motion, and playable audio for sound. Use the same project files as Asset Library. Never include private review messages in media.

Track results only in docs/game/checklist.md. Use the IDs shown on the dashboard. Example syntax below illustrates the required English prefixes. Replace every sample with actual evidence. Never infer owner approval from a file or generate a decision on the owner's behalf.

    - title.research | Verified | First-session comparison in launch brief
    - title.boot | Verified | Clean profile test on build 12
    - title.return | Verified | Resume and interrupted save tests on build 12
    - title.concept | Verified | Owner approved B - decision record 7
    - title.layout | Verified | Focus and safe-area review on build 12
    - title.background | Verified | Minimum-device test on build 12
    - title.motion | Verified | Idle and skip recording on build 12
    - title.audio | Verified | Headphone and mute review on build 12
    - title.progression | N/A | One static harbor for all chapters
    - title.live | Verified | Owner approved build - build 12 decision record 9

For approved direct play set mode to direct and record a single parent decision such as

    - title | N/A | Owner approved direct - decision 4, instant practice has no pre-play choice

Keep title.research, title.boot and title.return active. Archive obsolete decisions on route changes. For title mode only background, motion, audio and progression allow individual exclusions with reasons. Track approved files using [source digests](../references/workflow/checklist.md) and reopen checks when designs, runtime evidence or scope change. The tool checks recorded fields and media presence. Review the actual decisions, playback and evidence manually.

## Asset gallery

Group music, effects, animation and graphics by review family. Include approved media files in each family's references. The gallery pairs them with candidates, recorded status and available proof. Use animated GIF, APNG, WebP or a browser-compatible video for motion. For sprite sheets or engine-only formats, attach a rendered clip as review proof. Use a playable audio export for unsupported codecs. Open the original for native-size inspection.

Media links are local and relative to the dashboard. Keep the project tree together. Run review-sync before regeneration, since status reflects the last recorded review. Missing or unsupported sources cannot establish visual or audio approval.

## Spatial Audio

Maintain [spatial-audio.json](../references/audio/spatial-audio-records.md). Refresh the dashboard and open Spatial Audio for the matched engine and Steam Audio captures, performance differences, owner choice and per-target checks. The panel uses local recordings only. The utility does not install a plugin, capture audio or measure game performance.

## Playtests

Maintain [question records and evidence](../references/mechanics/playtests.md) in docs/game/playtests.json. Open Playtests from dashboard.html or follow a play.* checklist link to the matching question. Use the existing balance.json observations for human session summaries. Development views defer future checks. Release checks require a verified answer or a reasoned exclusion for every question. Preserve owner approval separately.

## Security

The agent [automatically runs reviewed local tools](../references/security/testing/automated-checks.md#automatic-local-execution) on relevant changes and all applicable checks for release candidates. Confirm only a new installation, external project data transfer or cost before proceeding with that action.

For automated checks set the row's `scan` field to `pending` before execution, then `completed`, `missing`, `failed` or `incomplete`. Only completed runs with reviewed results can pass. Manual checks omit scan. If a manual substitute fully covers the requirement, document the replacement and its evidence before changing the method. Keep the worst unresolved outcome when combining multiple runs.

Maintain docs/game/security.json with the [security guide](../references/security/index.md). New projects receive an empty record. Existing games can add it without recreating their other files. The usual dashboard refresh generates security.html and linked checklist rows. Rendering never starts a scanner, contacts a service or copies raw findings into HTML.

```json
{
  "engine": "godot",
  "basis": "Private solo puzzle with local saves only. No account, uploads, mods, shared scores or payments.",
  "features": [],
  "checks": {
    "files": {
      "inputs": ["src/save.gd", "tests/save_test.gd"],
      "tool": "manual",
      "observed": "A truncated save restored the prior slot without changing the adjacent profile.",
      "result": "pass"
    }
  }
}
```

This partial example leaves other checks and the stamp open. Choose engine godot, unity, unreal or other. Explain included and excluded capabilities in basis. Supplement delivery.json targets and online status and multiplayer.json play, PvP, voice and Steam settings with applicable features. Supported IDs are local, online, accounts, cloud, multiplayer, social, ranking, competitive, economy, purchases, ugc, service, steam, web, android, ios and console. Declare ambiguous store names explicitly. The four levels are computed from the combined scope. Remove inactive rows only after reviewing the scope change and preserving necessary evidence privately.

1. From the project root run `python3 -B /path/to/game-development/scripts/game_security.py`. It lists required security.KEY checks and expected stamps. Use the part after the dot in checks. Every project covers files, secrets, dependencies, engine and package. Package is Later until a candidate SHA-256 exists unless explicitly reviewed earlier. Missing or malformed scope blocks completion.
2. Run [the checks](../references/security/testing/automated-checks.md) on the actual project. Include at least one tracked, nonempty, project-relative file per row in inputs. Include the relevant implementation, tests, lockfiles or sanitized evidence. Keep paths local and avoid symlinks. For multiple methods record the primary tool and summarize all coverage in observed. Choose manual, gitleaks, osv-scanner, syft, grype, trivy, zizmor, cargo-deny or other. Include version for tools. Do not store credentials, receipts, player records or raw findings.
3. Record pass, blocked or low in result. A low risk needs both reason and plan. Include ownership and the next review point. Missing evidence, unresolved impact and untriaged findings stay open. After actual review set stamp to the printed hash for that row. Never refresh stamps automatically. Rerun the command. Exit status 1 indicates an open current check. A hash detects recorded input changes and cannot prove that a scanner ran.
4. Recheck affected rows on every change. Update inputs when relevant files are added. Changes to selected features and targets can reopen the whole scope. For every candidate set quality.json current.build and current.sha256 first, repeat all applicable checks including the packaged artifact, then record new stamps. The existing release-check verifies the actual package hash and enforces the checklist. The page displays safe method and status labels only.

## Architecture

Every game has a core flow and an owner for each mutable fact. The agent reads the implementation and tests, traces a representative action, and maintains docs/game/architecture.json. Initialization creates a blank record for new projects. Add it to existing games without overwriting other records. A missing record appears as one open check. Once the core flow is described, each system contributes one check. There is no minimum pattern count.

Run the usual dashboard refresh and open architecture.html. It reads local records, shows the flow, lets you inspect incoming and outgoing calls and events, and links to individual system checks. Source and test links download project files locally. The generator never runs code, tests or game scenes. Use approved project-relative paths to regular files. Keep secrets, dependencies outside the project, symlinks and hidden files out of the records.

### Minimal record

This example describes a single-system game. Replace the example paths and observations. Start passed as false.

```json
{
  "flow": {
    "input": ["drill", "Tap the target"],
    "validation": ["drill", "Reject a tap outside the active target"],
    "change": ["drill", "Increase run.score once"],
    "feedback": ["drill", "Show the new score and a hit marker"],
    "restart": ["drill", "Cancel old timers and reset run.score"]
  },
  "systems": [{
    "id": "drill",
    "responsibility": "Resolve target taps",
    "owns": ["run.score"],
    "sources": ["src/drill.gd"],
    "tests": ["tests/test_drill.gd", "proof/retry.md"],
    "observed": "Hit counted once, miss ignored, retry started at zero",
    "passed": false
  }]
}
```

Use short lowercase IDs with hyphens. The change step must point to an owner. Describe persistence or intentional reset in the restart step. Use the same canonical field name for every reference to a mutable value. Stateless consumers use an empty owns array. List files that implement or test this responsibility. A small game may use a local replay report. Maintain a short actual result with accepted, rejected and retry paths. Do not use this manifest itself as proof.

### Relationships and checks

The following is a partial system record showing optional fields. Include only actual relationships. Define hud and input separately and connect them to the core flow. Use the [pattern catalog](../references/engineering/patterns/index.md) for the exact lowercase IDs.

```json
{
  "depends": ["input"],
  "inputs": ["data/rounds.json"],
  "machine": {
    "initial": "active",
    "edges": [["active", "timeout", "done"], ["done", "retry", "active"]],
    "denied": "A tap after timeout left the score unchanged"
  },
  "events": [{
    "name": "point-awarded",
    "to": ["hud"],
    "delivery": "queued",
    "duplicate": "HUD ignored repeated award IDs",
    "cleanup": "Old round messages discarded on restart",
    "overflow": "Coalesce cosmetic refreshes without changing score"
  }],
  "patterns": [{
    "id": "event-queue",
    "why": "Batch simultaneous HUD updates after score settlement",
    "alternative": "Direct updates redrew the HUD on every hit"
  }],
  "assets": ["art/target.png"],
  "algorithms": ["aim"],
  "multiplayer": true
}
```

- List direct implementation dependencies under depends. Keep event routes on the publisher and use immediate or queued delivery. Do not encode callbacks as direct dependencies. Trace each cycle and resolve ambiguous ownership. State loops are allowed. For guarded transitions use distinct trigger names including the guard.
- For a singleton or mutable global add global with why and reset. For an object pool add pool with reset and overflow, including capacity behavior. Record state machines for State and publisher links for Observer and Event Queue. Register only patterns that actually solve a problem.
- For performance work include measurements such as `[{"metric":"Frame time p95","scenario":"Same 500-hit burst on minimum device","unit":"ms","before":22,"after":14,"goal":"max","target":16}]`. Use max for ceilings and min for floors. Every optimization pattern requires measurements. Preserve the original run data in tests.
- Use Asset Library source paths, unprefixed Algorithms IDs and a multiplayer flag only where relevant. These links never substitute for separate asset, algorithm or network verification.
- The agent can test and apply internal changes that preserve behavior. For a proposed save compatibility, multiplayer authority, core rule or new cost change, add the applicable decisions key (saves, authority, rules or cost) with null. Ask the owner one at a time before implementation. Replace null with the actual approval reference or drop the proposed change and restore the agreed scope.

### Review and refresh

Run focused tests and play the path. Set passed true only after the checks succeed. Refresh, inspect the affected system and record its Review fingerprint as reviewed on that system. Refresh again. The agent handles this workflow. An unchanged fingerprint preserves review across builds unless project evidence is stale. Release-specific approvals and device checks remain separate.

The fingerprint covers each system record, its source, test and input file contents, its own flow stages, declared direct dependency responsibilities and owned fields, and incoming event contracts. List any implementation file that must invalidate another system in that consumer's inputs. Mere proximity in the graph does not reset unrelated reviews. Update the record after adding, moving or removing systems. Unlisted dependencies cannot be detected from hashes. A changed file is a prompt to inspect and retest. Never mark a failing test as passed by refreshing a fingerprint.

## Multiplayer

Select Multiplayer from the dashboard or open `docs/game/multiplayer.html`. Maintain [multiplayer.json and multiplayer-tests.json](../references/multiplayer/records.md). Refresh after each relevant test. The local page and generated mp.* checklist read those records directly. A dashboard refresh never launches clients, starts a service or contacts other players.

## Design System

[Shared icons](../references/assets/game-icons.md) use one components rule per family and Icons entries in asset-library.json. The same entries populate Design System and Asset Library. Filter by purpose or provider. Size strips are display previews. Verify the actual engine output separately. Use the optional icon_export.py helper only for monochrome PNG masks.

Record [genre and presentation priorities](../references/workflow/genre-priorities.md) in discovery.json. On refresh the priority panel compares applicable genres with the chosen experiment. Later checks stay outside the displayed denominator but remain required for release and Discord readiness.

Choose **Components** on the dashboard to open `design-system.html#showcase`. Maintain [showcase.json](../references/design-system/showcase.md) and checklist results together. Start the local dev build separately to use live URLs. Native scene names remain text.

Open `docs/game/design-system.html` from the project dashboard. New projects start with temporary [design records](../references/design-system/records.md). Add the same record to existing projects before release. Refresh the dashboard after sample, implementation or evidence changes. The page works offline and shares its audit with the release checklist.

## OpenFX

Follow the [OpenFX production and record guide](../references/pixel-art/openfx.md). Register adopted exports as individual UI, Items, Animations or VFX entries. Use the asset-library.json openfx field. Dashboard refresh reads local sheets and layered PNG exports, links approved rules and runtime screens and derives one checklist item per export. Nothing is installed or downloaded during refresh.

## Asset Library

Use [Materials](#materials) for adopted 3D surfaces and their channel previews.

For Godot projects use the [Godot import records](#godot-imports). The Godot type filter works together with provider, origin, status and search. Keep the actual provider even when an add-on is listed on multiple sites.

Filter by Sketchfab to compare [model records](../references/assets/sketchfab.md) and inspect the local engine evidence. Refresh after changes to the original, derivative, evidence or rights. No network or account access occurs during refresh.

Filter by GameDev Market for [public comparisons and licensed imports](../references/assets/gamedev-market.md). Keep shortlist records metadata-only. Only approved imports enter the checklist. Preserve the private original, licence record and export evidence outside public files. Regenerate locally after a change. Never publish the generated library with restricted previews.

Follow [asset sourcing and record formats](../references/assets/sourcing.md). Filter by Origin and Provider to compare candidates, adopted imports and other assets. Only adopted imports create provenance checks. Dashboard refresh updates the [local notices draft](../references/assets/distribution.md) while preserving manual edits. Remote previews are never fetched.

Open Asset Library in the dashboard gallery or open docs/game/asset-library.html directly. The dashboard command rebuilds both pages. Keep the generated page, like the dashboard, out of review source folders and shipping builds. It embeds geometry and internal notes. Keep media at their project-relative paths. No server, CDN or package install is required.

The agent maintains optional docs/game/asset-library.json. Start with an empty list. Existing files in review.json appear automatically, including unclassified families under Other. Enrich existing files using their exact source path. Match the review family to a category where practical. For finer grouping use category overrides and searchable notes. Supported categories are Characters, Monsters, Animations, VFX, Environments, Items, UI, Audio, Voices, 3D Models and Other.

Only set planned to true for an individually owner-designated deliverable, including a named variant with its own expected path. Never expand a brief, count, genre convention or deleted file into planned work. Confirm ambiguous targets one at a time. Keep the flag after production so the same checklist row moves from Missing to Needs verification to Verified. Register the real source in review.json and complete its checks. Record owner-approved retirement with a reason in the project decisions before dropping a planned flag. Never silently remove a missing commitment.

Example with an existing monster, one explicitly requested effect and an existing model:

    [
      {
        "name": "Moss guard", "category": "Monsters", "source": "art/guard.png",
        "notes": "Forest variant. Shield bash after two steps.",
        "clips": [
          {"name":"Idle", "start":0, "count":4, "width":32, "height":32, "fps":6},
          {"name":"Attack", "start":4, "count":6, "width":32, "height":32, "fps":12}
        ],
        "related": ["audio/bash.ogg", "proof/bash.webm"]
      },
      {"name":"Shield sparks", "category":"VFX", "source":"fx/sparks.png", "planned":true},
      {"name":"Gate", "category":"3D Models", "source":"art/gate.glb",
       "obj":"proof/gate-low.obj", "related":["proof/gate-turntable.mp4"]}
    ]

- Use actual game timings and names. Clips use zero-based row-major frames on a uniform, unpadded image grid. The viewer supports motion selection, looping, speed and single-frame steps. For packed atlases, variable durations, particles and skeletal animation provide rendered proof instead. Related audio plays independently. Use a recorded clip to judge synchronization.
- Use an OBJ source or a separate static OBJ preview (up to 1 MB, 8,000 vertices and 5,000 faces). Rotation, zoom and wireframe show approximate geometry only. Include a rendered turntable for lighting, materials, rigging and motion. Review the original in-engine. Add related media to the review record as proof when used for verification.
- After updates open the local page, check search, category and status filters, confirm missing counts against designated targets, inspect representative previews and confirm the dashboard link back. A stale review cannot show green in the library. Resolve review-sync errors before sign-off.

### Materials

Follow [material production](../references/3d-art/materials/index.md). In asset-library.json create one Materials entry per adopted surface or independently reviewed variant. Use a stable project-relative source file such as a recipe, native material or editable master. Track it in an asset review family. Keep candidate studies separate. A game without registered materials has no new gate.

```json
{
  "name": "Inn beams",
  "category": "Materials",
  "source": "art/oak/recipe.json",
  "material": {
    "family": "inn-timber",
    "method": "Matsynth",
    "revision": "5a34614fb7f1a9ef6c55a04848bae5c9c2a77e18",
    "recipe": "Oak seed 32, five boards, wear 0.91, 2048 square. Repeat with the tracked Rust driver.",
    "choice": "Background kit. Varied grain remains legible across repeated beams.",
    "rights": "Original driver and dye. Record actual output rights review here.",
    "mode": "baked",
    "width_m": 1.25,
    "channels": {
      "base": "art/oak/base.png",
      "normal": "art/oak/normal.png",
      "roughness": "art/oak/rough.png",
      "height": "art/oak/height.png"
    },
    "inputs": {"driver": "art/oak/bake.rs", "runtime": "game/oak.tres"},
    "mapping": "Board-local UV along the beam. End cuts mapped separately.",
    "import": "sRGB base, linear data, tangent +Y. Height used only for bump.",
    "sample": "proof/oak-neutral.png",
    "scene": "proof/oak-in-game.png",
    "style": "match",
    "observed": "Replace with actual build, device and seam observations.",
    "budget": "Replace with measured texture memory and frame impact.",
    "passed": false
  }
}
```

- Use method Matsynth, scan, authored or hybrid. Matsynth and hybrid need revision and recipe. Keep the existing provenance record for external assets. Explain the selection, rights, mapping, import, target budget and result. Use width_m for the positive real-world width represented by the tile or preview.
- Link family to the ID of a Design System rule with area art and kind sample. Include the representative swatch and application in the existing art approval. Compare each surface with the approved family. For style different require approval and reason. Keep a separate local sample and actual engine scene. Preview images use PNG, JPEG, AVIF or WebP. Track original and exported dependencies by label in inputs.
- Baked surfaces require base. Include normal, roughness and height or explain missing channels in omitted. Metallic, ao and mask are optional. For runtime mode link shader to an existing Shaders source. Runtime and other changing surfaces need states mapping at least two names to distinct local captures and a fallback description. Shader Lab shows the states for the linked shader. Set critical true and algorithm to the registered system ID for rule, fairness or performance critical updates.
- List the material source under assets on each applicable map. Maps shows surface scale and review status. Algorithms links the relevant material from the matching system. These links do not substitute for the separate map, shader and algorithm tests.
- Set passed true only after in-game verification. Sync the usual asset reviews and refresh the dashboard. Changes to recorded inputs, images, linked shader source, family approval or material metadata reopen review. Do not register each PBR channel as a separate mandatory asset. Rendering reads local evidence only.

### Shader Lab

Use [the shader guides](../references/shaders/index.md). Dashboard refresh creates shader-lab.html from Shaders entries in asset-library.json. Include the source in a review group. Register authored, modified and gameplay- or performance-critical effects only. No separate list or empty-game checklist item is required. Example row with illustrative values:

```json
{
  "name": "Shore foam",
  "category": "Shaders",
  "source": "effects/foam.frag",
  "shader": {
    "mode": "runtime",
    "authoring": "original",
    "material": "Harbor water at the pier",
    "decision": "Stock water obscured the edge. Runtime UVs follow tides better than a loop.",
    "production": {
      "scope": "representative",
      "techniques": ["noise", "shaping-functions"],
      "purpose": "Keep the landing visible at high tide.",
      "parameters": "Density 1–4 and distortion 0–0.2 preserve the outer rim at both extremes.",
      "overlap": "Four visible piers at peak tide stayed within the GPU budget.",
      "delivery": "clear",
      "layers": [{"name": "Shore mask", "capture": "proof/pier-mask.png"}]
    },
    "style": "Ocean palette review 3",
    "rights": "Original code and studio noise map",
    "dependencies": ["textures/noise.png"],
    "before": "proof/pier-off.png",
    "after": "proof/pier-on.png",
    "performance": "Minimum device A, build 12, 720p GPU 9 to 10 ms against 16 ms",
    "compile": "First encounter captured after cold boot",
    "targets": "720p and ultrawide shoreline checked",
    "fallback": "Static edge on low quality",
    "comfort": "Reduced motion holds edge without flicker",
    "observed": "Player can locate the landing during high tide",
    "passed": false
  }
}
```

Set mode to runtime or baked. Include inputs, shared includes and baked outputs in dependencies. Record actual engine observations and distinct image or video evidence before setting passed true and completing the normal asset review. For external code set authoring to external and supply top-level provenance including approval. Use shader.algorithm only for a critical algorithm registered in algorithms.json. Changes to the source, parameters, inputs or captures reopen the review.

**Production review.** Preserve verified snapshots with unchanged shader records and files. New or changed effects need shader.production. The existing Shader Lab checklist row reports gaps. Use the [technique guide](../references/shaders/book-of-shaders.md) and record the player cue, parameter limits and observations under peak overlap. Use one or more technique IDs from coordinates, shaping-functions, colors, distance-fields, transformations, patterns, random, noise, voronoi, fbm or use other with a description in the purpose.

- Use scope `standard` for before and after alone. For `representative`, `complex` or `issue`, attach at least one distinct intermediate capture in layers. Keep their order and use after for the final result. Use local PNG, JPEG, WebP, GIF, MP4 or WebM evidence.
- Set delivery to `clear` for a settled choice. Explain responsiveness, quality, GPU cost and memory in shader.decision. For uncertainty set delivery to `compare` and add the following comparison object under production. Capture the same scene on both paths. Record the chosen shader.mode. If the change affects core presentation or gameplay, include production.impact and the owner's explicit production.approval before implementing it.

```json
{
  "scene": "Pier, build 12, device A, 720p, camera 3, seed 9, tick 450, four piers",
  "runtime": {"capture":"proof/live.png","gpu_ms":10,"memory_mib":2,"response":"Follows tide","quality":"Stable edge"},
  "baked": {"capture":"proof/bake.png","gpu_ms":9,"memory_mib":8,"response":"Fixed loop","quality":"Drifts at high tide"}
}
```

**Optional WebGL 2 playback.** Only after manual review of a self-contained local .frag or .glsl file up to 128 KiB, set shader.webgl_review to its exact lowercase SHA-256. Use a complete GLSL ES 3.00 fragment with main(), explicit output and optional uniforms uResolution (vec2), uTime (float seconds), uColor (vec3), uIntensity and uScale (float). Speed scales elapsed time. No texture channels, arbitrary scripts or multipass support. Use captures for engine-only effects. Remove the field to disable preview. Refresh after edits and review again before updating the digest.

Optionally add density (0–16, uDensity) or distortion (0–1, uDistortion) to every preset when used by the fragment. Both uniforms are floats. Scrubbing or stepping by 1/60 second pauses playback. This is a preview clock, independent of game ticks.

Optional shader.presets accepts named settings such as `{"Harbor":{"color":"#80d8ff","speed":1,"intensity":1,"scale":1}}`. Keep speed within 0–4, intensity 0–2 and scale 0.1–4. Controls are temporary. Record approved settings in the source record and verify again in play. Only press Play for trusted effects. Never publish embedded source without clearance.

### Palettes

Set `- Art style: Pixel art` in progress.md for pixel games. For other games enable only an agreed limited-color direction with `- Art style: Limited palette`. Add this field to existing records when applicable. A palettes.json file or explicit palette assignment in Asset Library or Maps also activates review. Unrelated projects need no empty manifest or exclusions. Keep the UI of the dashboard neutral.

Research [Lospec](../references/pixel-art/lospec.md) and original options. Keep candidate snapshots and original preview images in the game project. A snapshot is JSON with name, author, ordered colors and an optional source url. Preserve duplicate indices. Use the [selection procedure](../references/pixel-art/palette-selection.md). Below is a shortened illustration of docs/game/palettes.json using project-relative file paths. Replace all sample observations and values with real evidence.

```json
{
  "research": "Compared Lospec dark ramps and studio palettes for cave contrast",
  "choices": [
    {"id":"night","file":"art/night.json","scene":"proof/night.png","note":"Clear pickups in shadows"},
    {"id":"dawn","file":"art/dawn.json","scene":"proof/dawn.png","note":"Soft distant terrain"},
    {"id":"pine","file":"art/pine.json","scene":"proof/pine.png","note":"Strong tree silhouettes"},
    {"id":"fog","file":"art/fog.json","scene":"proof/fog.png","note":"Low separation at the exit"}
  ],
  "selected": "night",
  "approval": "Owner chose Night with the action clip in art review 3",
  "rights": "Original studio palette and artwork, provenance record 7",
  "roles": {"cloth":["#1A1C2C","#F4F4F4"],"bark":["#1A1C2C","#F4F4F4"],"forest":["#1A1C2C","#A7F070"]},
  "families": {
    "actor":{"roles":["cloth"],"alpha":[0,255]},
    "trees":{"roles":["bark"]},
    "pines":{"roles":["forest"],"variant_of":"trees","review":"Matched silhouette and value order under trees"}
  },
  "contrast": [
    {"use":"Prompt","foreground":"#F4F4F4","background":"#1A1C2C","minimum":4.5,
     "cue":"Button outline and label","observed":"Legible on the target handheld during combat"}
  ]
}
```

Use a real material relationship for variants. Every named ramp uses the selected snapshot's colors. Alpha defaults to [0,255]. For an established approved baseline only, set existing to true and prior_approval to the earlier decision reference. Supply its actual choice and preview instead of manufacturing four retrospective concepts. For a new direction require four distinct scenes. Use one joint art approval. After verifying the chosen art, rights and role definitions, copy the Design System approval fingerprint into reviewed. Refresh again. The fingerprint records the decision and never grants approval itself.

- **Asset Library** — Add `"palette":"actor"` to each applicable entry in asset-library.json. For editable sources specify palette_png as a project-relative static PNG export. Register existing production sheets and individual animation frames through normal asset review. A non-art PNG can use palette_excluded with a concrete reason. Planned assets without files wait for production. At least one representative source is required. The scanner checks visible RGB and allowed alpha separately and shows counts and the first offending pixel. It reads PNGs up to 16 megapixels and 65536 visible colors. Keep source sheets smaller or split them into audited frames.
- **Exceptions** — Follow [variant and repair rules](../references/pixel-art/palette-variants.md). For an approved isolated addition, put palette_exception on that entry with colors, reason, approval, sha256 of the inspected PNG and baseline equal to the reviewed fingerprint. Changes to the file or baseline reopen it. Do not add rendered colors as source exceptions.
- **Maps** — Link tilesets through assets. Set palette to the active family on a map with a biome or palette variant and palette_observed in the engine report to the in-play result. Source violations remain visible independently of the map traversal checks.
- **Accessibility** — Record each critical opaque sRGB pair, its use, project minimum ratio, non-color cue and gameplay observation. The numeric comparison uses the unrounded ratio. It cannot certify accessibility. Verify the final composite in motion.
- **Shader Lab** — For each registered shader add palette_observed under shader. Use its actual before and after evidence. PNG color counts are descriptive. Video and complex rendered captures still require observed comparisons.
- **Checklist** — Review the Palettes group on refresh. Missing evidence or source differences block verification. Address affected assets and compare again. Other release, asset, accessibility and engine checks remain independent.

### Maps

Open maps.html locally. Maintain docs/game/maps.json for any game where traversal or spatial layout matters. For a game without relevant spaces use `{"maps":[],"excluded":"Single-screen trivia without spatial decisions"}` with the actual reason. Each registered map adds a release check. Follow [editor selection](../references/levels/editor-selection.md). Edit only the original. Maps displays read-only layers, markers and portal links.

New projects start with editor_selection. Keep this key and fill it once when spatial play applies. Existing manifests without the key keep their reviews. On a tool change add or replace editor_selection, obtain migration approval and retest the representative map. Set editor to the same versioned name on the decision and representative map. Record the real edit and import results. If a concrete uncertainty required testing an alternative, include both uncertainty and comparison with the measured difference. Otherwise omit both. The map.editor.selection check depends on the representative map's verification.

For LDtk follow [the source and import contract](../references/levels/ldtk/automation.md). Use the project file and level_iid in place of tmj. Existing manifests can opt into per-level comparison by adding level_iid. In Maps toggle IntGrid and Auto paint over aligned base layers. Follow Asset Library links for external sheets and Algorithms links for actual route cases. A mismatch blocks that map. Keep independent map reviews.

Example manifest with illustrative paths and decisions:

```json
{
  "editor_selection": {
    "editor": "Tiled 1.12.2",
    "representative": "village",
    "reason": "Isometric streets require tile picking across chunk edges",
    "iteration": "Repainted a market corner and re-exported in 22 seconds",
    "integration": "Reimport preserved door events and the blocked alley"
  },
  "maps": [{
    "id": "village",
    "editor": "Tiled 1.12.2",
    "kind": "authored",
    "revision": "r2",
    "approval": "Owner layout review 2",
    "source": "levels/village.tmx",
    "dependencies": ["levels/terrain.tsx", "levels/rules.txt"],
    "tmj": "proof/village-audit.tmj",
    "export": "proof/village.json",
    "assets": ["art/ground.png"],
    "algorithms": ["pursuit"]
  }]
}
```

Use unique lowercase IDs with hyphens. Asset paths must match registered Asset Library sources. Algorithm IDs must match algorithms.json without the alg. prefix. Omit irrelevant lists. Supply tmj for Tiled tile validation using a flattened-dependency audit copy with embedded tile definitions and numeric arrays. The tile count includes occupied tile layer cells across groups and chunks, excluding tile objects. Omit tmj for other tools. Report actual tile checks in the engine either way.

Example engine export with pixel coordinates from the top left. Use project-relative paths and the exact Version in progress.md. Replace sample observations with actual results. Limit each JSON report to 4 MB. Use separate records for floors or large regions.

```json
{
  "id": "village", "build": "v1", "width": 960, "height": 540,
  "layers": {"Ground":"proof/base.png", "Collision":"proof/solid.png", "Navigation":"proof/routes.png"},
  "tiles": 1480, "tiles_valid": true,
  "objects": [
    {"id":"entry","kind":"spawn","x":48,"y":80},
    {"id":"market","kind":"audio","x":320,"y":160,"w":128,"h":96},
    {"id":"return","kind":"portal","x":700,"y":110,"target":"village","arrival":"entry","required":true}
  ],
  "imported_ids":["entry","market","return"],
  "routes":"Reached market and returned after unlocking gate",
  "collision":"Capsule stopped at walls, passed doorway",
  "zones":"Camera stayed inside. Market audio faded at exit.",
  "play":"Packaged build round trip, controller replay 4",
  "performance":"Target device, 12 ms p95 during transition",
  "passed":false
}
```

Provide aligned PNG, JPEG or WebP layers in draw order. Use named object kinds for spawns, NPCs, events, camera bounds, audio and lights. Export expected gameplay objects separately from observed imported_ids. Portals require target map and arrival object IDs. For simple static movement add optional walk rows like `["...",".#.","..."]` using dots for open cells and hashes for blocked cells. Every spawn must reach every required marker by four-way movement. Limit to 262144 cells. For other movement models use actual game tests.

For generated or hybrid kinds include four distinct string seeds and replay observations in the export. Hybrid records need generator_approval in addition to layout approval. Set passed true only after engine checks. After inspecting the layout and evidence, record the Review fingerprint as reviewed on that manifest entry. Refresh again. Changed dependencies, metadata or arrival positions reopen review. Never copy a fingerprint without review.

### Accessibility

Register actual play blockers immediately at any level. Set blocker to a concrete description such as "A player without a microphone cannot confirm extraction". This prioritizes the row and prevents exclusion. For substantial impacts only, add decisions with the relevant keys, for example `"decisions":{"fairness":null,"cost":null}`. Allowed keys are rules, fairness and cost. Ask one at a time and replace each null with the owner's decision reference for the chosen approach. Leave unresolved choices pending. Ordinary fixes need no decision record. Verification still requires a passed replay of the blocked task.

Open accessibility.html after dashboard refresh. Maintain docs/game/accessibility.json. Existing projects can add it directly. The 28 Basic checks always appear. Use the short IDs shown on the page as keys. Checklist IDs add the access. prefix. Link an existing play report with a project-relative file: path or a verified observation plus the standard @sha256 evidence reference.

```json
{
  "checks": {
    "vr": {"excluded": "Flat-screen game with no headset mode"},
    "navigation": {
      "implemented": true, "passed": true, "build": "rc2",
      "device": "PC minimum preset", "input": "Controller",
      "task": "Start, rebind, pause and recover",
      "observed": "Focus restored after restart",
      "evidence": "file:proof/controller-rc2.md",
      "player_test": "Internal test only",
      "claim": "Controller navigation in menus",
      "limitations": "Desktop build only",
      "feedback": "Focus issue fixed and rechecked in rc2"
    },
    "objective-recap": {
      "area": "Cognitive", "level": "Intermediate",
      "label": "Recover the current task after returning",
      "implemented": false
    }
  }
}
```

Use the exact Version in progress.md. Replace examples with observed evidence. Registered Intermediate and Advanced checks require a lowercase ID, area, level and label. Areas are Motor, Cognitive, Vision, Hearing, Speech and General. Use a specific excluded reason alone for inapplicable tasks. Leave unimplemented or failed tasks open. Set passed false on a regression. Only verified rows with claim text enter the internal store draft. Keep feedback anonymous. See [the workflow](../references/accessibility/index.md).

### UI References and UI Inspector

Open ui-references.html and ui-inspector.html from the local dashboard. Both use docs/game/ui-review.json. Existing projects can add this record without reinitializing. Follow the [screen review guide](../references/ui/game-ui-database.md). Use lowercase IDs with hyphens, project-relative PNG or JPEG captures up to 12 MB each and stable public HTTPS links. Replace the illustrative values with observed evidence.

```json
{
  "screens": [{
    "id": "inventory",
    "task": "Equip a weapon and return to combat",
    "target": "PC controller, 1920x1080, Korean",
    "build": "playtest-12",
    "references": [{
      "game": "Example title and edition",
      "platform": "PC controller",
      "state": "Inventory selection",
      "date": "2026-01-12",
      "url": "https://example.org/gameplay",
      "timestamp": "03:14",
      "observed": "Focus returns to the equipped item",
      "decision": "Keep focus to avoid traversing the list again"
    }],
    "capture": "proof/inventory.png",
    "before": "proof/previous.png",
    "layout": "Measured bounds against inventory.panel and checked safe insets",
    "visibility": "Selection remains visible without color and targets stay clear",
    "interaction": "Cancel returned focus to the original slot in replay 12",
    "coverage": "Checked controller, long labels and 16:10 in build 12",
    "passed": false
  }]
}
```

Omit before if unavailable. For still-only research record a screen-level video_gap explaining the limitation and alternative verification. Only add reference preview and permission together. Keep private captures and generated pages out of public builds. Use separate records for significant variants. Set passed true only after actual play and visual checks. Copy Review fingerprint from UI Inspector to the corresponding reviewed field after review and refresh. Changing that record or its images reopens the affected row. For a project without UI, use an empty screens list with a concrete excluded reason.

### Algorithms

Register only systems critical to game rules, fairness or performance. With no qualifying systems, set systems to an empty list and explain why in excluded. The scope check remains open until a reason is recorded.

Dashboard refresh publishes docs/game/algorithms.html from algorithms.json and local game captures. Existing projects can add the file without rerunning initialization. Use the [topic router](../references/algorithms/index.md) and [capture contract](../references/algorithms/interactive-debugging.md). The dashboard never starts a server or executes engine code.

### Highlights

Dashboard refresh generates highlights.html from docs/game/highlights.json. Add the record manually for an existing project. Every game needs a reviewed candidate and decision for `highlights.selection`. Keep the candidate even if rejected and explain why. No footage is required for a private project. Public status comes from delivery.json. An unknown scope leaves `highlights.intro` open. See [moment selection](../references/marketing/viral-moments.md).

    {
      "candidates": [{
        "id": "rescue", "system": "Shared tether",
        "scenario": "A missed jump pulls the rescuer over the edge.",
        "reproduce": "Bridge save, two local seats. Jump late and reel in at the ledge.",
        "reason": "Both players can see who caused the reversal.",
        "source": "Local playtest, bridge checkpoint",
        "shot_review": "Keep both silhouettes visible against the sky."
      }],
      "decision": "Choose rescue over a solo jump because it shows shared risk.",
      "cuts": [{
        "primary": true, "scene": "rescue", "channel": "Shorts", "format": "9:16",
        "duration": "12s to show both attempts", "build": "0.4", "capture": "scripted",
        "storyboard": "0–3s tether, 3–8s miss, 8–12s reversal and title",
        "claim": "One rope connects both players.", "video": "promo/rescue.mp4",
        "rights": "Original visuals and cleared effects, no voice chat.",
        "review": "At 8s both falls read on phone, muted and with effects."
      }]
    }

Use nonempty text fields and unique scene IDs. Begin with an empty cuts array. Public games need exactly one primary cut linked to a candidate. Use live or scripted per [capture definitions](../references/marketing/capture-provenance.md). Record the actual source build and a local project-relative MP4, WebM or MOV. Optionally include thumbnail, publication status and aggregate metrics. Never store credentials. Additional cuts have separate review states and cannot replace the primary by accident.

Review the encoded video, rights and claim. After explicit owner approval only, record the decision reference in `approval` and copy the page's review token into `approved_token`. The token binds the file, claim, channel, scene ID, build and capture type. It cannot verify who approved, decode a movie or prove rights. Never auto-approve. Approval is separate from publishing.

Match progress.md Version and quality.json current.build. When they advance, replay the scenario and check the mechanics, UI, sound and promise against the current build. If unchanged, record `compared_build`, `comparison` with specific evidence, `unchanged` true and `compared_token` matching the reviewed cut. Keep the original build. If changed, mark unchanged false and reshoot or revise, then obtain new approval. Use [performance notes](../references/marketing/video-performance.md) only when available. Dashboard refresh never records or uploads.

### Official Godot demos

The Asset Library adds independent **Screen checks** and **Reference trials** filters when indexed demos are present. Expand the first disclosure for the visible result, input method and design takeaway. Expand the second for the earlier engine or web trial, source files and an edge test. Search covers both. A visible response applies only to the described action. A revision warning means the source links and observation describe a different snapshot. Live web exports can also differ from the catalog.

Use the [demo workflow](../references/engines/godot-demo-workflow.md) to select relevant examples. Filter by demo topic alongside origin, provider and Godot type. Cards show source, catalog language and renderer, the suggested test and a live link only where listed. No dashboard network access is needed to read the records.

Example candidate in docs/game/asset-candidates.json:

    {
      "name": "Key rebinding", "provider": "Godot demos",
      "url": "https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/gui/input_mapping",
      "reason": "Compare saved bindings after restarting with another controller.",
      "godot": {"demo": "gui/input_mapping", "kind": "system"}
    }

For actual reuse follow [Godot imports](#godot-imports). Keep provider and url in provenance and extend provenance.godot with demo (exact catalog path), components (which upstream files were reused and where) and rights_review (observed terms per component). Set revision to the full lowercase commit hash actually used. The URL must match the official repository's /tree/REVISION/DEMO path. The snapshot revision is only a discovery default. Verify the chosen tree separately. Use the existing changes and proof fields for the modifications and game evidence. Missing or mismatched provenance keeps the same adopted checklist row open.

For adopted demos keep one checklist row. Supply three distinct observations in `provenance.godot`. For example, a game that supports rebinding might record the following after testing.

    {
      "behavior": "Remapped jump to F, restarted and pressed F. The character jumped.",
      "play_check": "Desktop export, keyboard. Applying the binding changed the tutorial prompt from Space to F.",
      "edge_case": "Assigned the reserved menu key to jump. Cancel restored the prior binding and prompt."
    }

Use actual game results. Record the normal action in `behavior`, the build, input path and visible feedback in `play_check`, and a failure or boundary with observed recovery in `edge_case`. For editor-only or invisible systems, describe why a player action does not apply and give the observed editor or exported artifact change. A missing device for a required player path is still unverified. Keep a short record in the existing proof file and retain visual evidence for failures and milestones. Keep `passed` false until these checks and the export check succeed. The validator rejects placeholders, repeated outcomes and direct copies of the matching reference. Review the proof for accuracy. Earlier adopted entries need the additional screen check on review. Candidates and unrelated Godot assets have no new requirements.

### Godot imports

Follow [Godot adoption and export](../references/engines/godot-imports.md). A root project.godot or a progress.md line such as `- Engine: Godot 4.6` activates `godot.reuse` in checklist.md. Record the comparison and decision even if direct work wins. Use N/A only with a genuine scope reason. No file should be planned just to complete this check.

Add a godot object at the top level of a shortlist candidate, or **inside provenance** on an adopted asset-library.json entry. Use an actual project-relative source such as the entry scene, plugin.cfg or extension descriptor. Keep the existing [provider, license and distribution fields](../references/assets/sourcing.md). Use Other for code or systems and the matching existing category for art. One adopted record supplies one provider checklist row. For example, the nested object for a runtime helper might look like this after verification. Replace all example evidence with real observations.

    {
      "kind": "runtime", "engine": "4.6.1 standard", "revision": "v1.2.3",
      "target": "Linux x86_64, Compatibility", "impact": "local",
      "comparison": "Reuses tested focus navigation across three grids without owning input settings.",
      "inspection": "Read all scripts at the tag. No autoload, binary, network or persistence.",
      "trial": "Clean project passed keyboard navigation, cancel and scene reload.",
      "export_check": "Export launched without editor. Controller focus returned to the same item.",
      "rollback": "Removed helper and restored the previous focus handler. Reload passed.",
      "proof": "proof/focus-export.txt", "passed": true,
      "code_only": true, "notice_only": true, "license_file": "licenses/focus-MIT.txt",
      "notice_review": "Reviewed the complete MIT grant and copyright. No bundled media."
    }

Use kind asset, shader, template, editor, runtime, system or native. For candidates keep only known fields. Adopted imports need the example fields through passed, plus the normal review and evidence. Store and AssetLib links trigger checks even if the object is missing. Set godot explicitly for other sources. For native dependencies use native and include binary_review with the verified binary origin and tested platforms. Use impact local, architecture, save or both. For the last three store the decision in provenance.approval, even on CC0. For save or both, include godot.migration with old-save and restoration results. For editor tools prove exported output works without the tool. For pure art document the clean import and removal test.

The final two lines apply to [notice-only code](../references/engines/godot-imports.md#notice-only-code). Store the actual complete UTF-8 license locally. The draft is for review. Shipped code requires provenance.credits pointing to the real packaged notice and credit_check recording the comparison. Keep that file separate from the draft. Add the installed package files to review sources, and the exact project settings, lock information and test artifacts to relevant references or proof. Refresh after changes. A missing, altered or failed test cannot count as a verified import.

### Character voices

Follow [Mirli casting and recording](../references/audio/character-voices.md). Add one Voices entry per spoken line and locale, including single-word calls. Use [Audio](#sound-effect-comparisons) for wordless reactions. Filter by speaker, language, audio type, tool and status. Search the original, script, emotion or scene. Playing a voice pauses other dialogue tracks. For an audition use a separate casting line ID, label the source as candidate A and list B, C and D under takes. Keep casting files out of shipping bundles. Include only dashboard-safe reference clips.

    {
      "name": "Arrival greeting", "category": "Voices", "source": "audio/en/inn/welcome.wav",
      "voice": {
        "tool": "Mirli", "line": "inn.welcome", "speaker": "Innkeeper", "locale": "en",
        "profile": "host-v1", "emotion": "Warm, relieved",
        "context": "First meeting after the storm", "text": "Come in and warm up.",
        "reference": "refs/host-en.wav", "takes": {"Softer": "proof/soft.wav"}
      }
    }

Require line, speaker, locale, text and emotion. Add original for translated lines. Keep the locale and line pair unique. Use planned only for explicitly designated targets. Include final audio in review sources. The review snapshot tracks dialogue metadata and the approved reference digest per line. Alternate takes are comparison material only. After editing refresh via dashboard and check affected rows before marking them Verified.

### Sound effect comparisons

Follow [Earshot sound design](../references/audio/game-sfx.md). Use the playable final mix as source. Add an sfx object to each effect or wordless reaction in asset-library.json. Keep music separate. Use project-relative audio exports and descriptive labels. Keep one master per source.

    {
      "name": "Oak door", "category": "Audio", "source": "audio/door.wav",
      "sfx": {
        "kind": "effect", "tool": "Earshot", "design": "door/shut",
        "trigger": "Door.Close on frame of contact, once per completed swing",
        "behavior": "World emitter at latch. Skip previous variation. Stop on unload.",
        "variants": {"Heavy": "audio/door-heavy.wav", "Light": "audio/door-light.wav"},
        "layers": {"Wood": "proof/wood.wav", "Latch": "proof/latch.wav"}
      }
    }

For a wordless cue, use the same speaker name as any related dialogue or name the creature group. Include the intended emotion. Do not add a dummy transcript, locale or dubbing requirement.

    {
      "name": "Startled gasp", "category": "Audio", "source": "audio/inn/gasp.wav",
      "sfx": {
        "kind": "reaction", "tool": "Earshot", "design": "gasp/breath",
        "speaker": "Innkeeper", "emotion": "Startled, catching breath",
        "trigger": "Window breaks while the innkeeper is awake",
        "behavior": "Play once before the spoken warning. Cancel on scene exit."
      }
    }

Within one card starting a track pauses the previous audio. Listen to isolated layers for defects and use the rendered mix to judge synchronization. Omit unused groups. Include all shipped variants in review sources and supporting stems in proof where applicable.

### Game audio checklist

Default to WAV masters. For Jsfxr, `sfx.jsfxr.mode` defaults to `wav`. Use `runtime` only after [separate approval](../references/audio/jsfxr.md#choose-playback). The library then labels the source as a WAV preview. Its checklist requires the benefit, runtime approval, mapping and playback evidence in addition to the listening decision.

For [pixel art listening decisions](../references/audio/jsfxr.md), use one Audio row per representative trigger. Put both local WAV paths under `sfx.variants` with the exact keys `Earshot` and `Jsfxr`. Start with `sfx.pixel_ab: {}`. After listening, record `choice` and `approval` inside that object and set `tool` to the actual master generator. Keep the audition files outside shipped and reviewed source globs. The Game audio check stays open for missing pairs, pending choices or mismatched masters. The library displays the decision and both players. Jsfxr masters also need a reason and a reproducible `sfx.jsfxr` record. Changes to the decision or recipe reopen the cue.

- Use one of sfx or voice per source. Set tool to the actual source, normally Earshot for effect or reaction and Mirli for dialogue. Store revision, seed and reproducible settings in production records. Add a reason for alternatives, including licensed or recorded sources. An explanation never substitutes for required permission. Retain external provenance and rights checks.
- The library can filter by type, tool and speaker across both categories. Existing sfx records without kind mean effect. Missing tool names appear as Unrecorded. Recover the original source before verification. Never infer the generator from a filename. Plain Audio entries such as music keep their existing workflow.
- Each recorded cue contributes one automatic check. An adopted cue retains its provider row with the same audio requirements. Only set planned for owner-designated targets. Never add missing cues for a silent game, a rejected audition or an unrequested dub. Mark temporary renders with "temporary": true and replace them before sign-off.
- Check triggers, cancellation, repetition and mix in gameplay. Compare reactions with the character's approved voice where available. Check actual dialogue against the script, speaker, locale and subtitle timing. Record the observed results and proof in review.json. Missing metadata, temporary renders and unverified playback remain open. Refresh after source, direction, tool, reference or trigger changes. Comparison-only variants, layers and alternate takes do not change the master's review. Track any shipped alternatives separately.

## Agent-managed consistency checks

For every game the agent creates docs/game/review.json from the actual project layout, keeps it in version control and updates it after each relevant change. Do not ask the owner to maintain the file. For example:

    {
      "families": {
        "icons": {
          "references": ["docs/game/art-direction.md", "refs/scene.png", "refs/icon.png"],
          "sources": ["assets/icons"]
        }
      }
    }

Include approval records and sample files as references. Use separate families for distinct rules. List non-overlapping source files or directories relative to the project root, including text, audio, exported assets and files with embedded art where applicable. Keep inventory and proof files outside scanned folders. Compare coverage against the actual project tree on resume. The tool discovers new files inside declared directories only.

Run review-sync --write after changes. This is an explicit rescan, not a background watcher. Pending rows are written before returning exit status 1. New files, changed files and changed references require fresh checks. For changed references obtain owner approval before adopting new standards. Review removed rows for broken dependencies and preserve the decision in project history before deleting retired rows. Renames appear as removal plus addition.

After actual review fill each item's checks with one object per applicable rule, for example {"rule":"Outline","observed":"1 px at native size","passed":true}. Attach proof as an object mapping relative comparison and runtime evidence paths to SHA256 strings from digest. Only set status to Verified after all comparisons pass. Preserve snapshot. Never refresh a hash to bypass review. Changed or missing proof reopens the row. Keep earlier revisions in version control.

Run review-sync without --write for a read-only check. release-check also requires the review to pass. The tool verifies recorded fields and hashes only. The agent must still inspect actual content, explicit approvals and rule coverage. If Python is unavailable, use equivalent file hashes and review records manually.

For existing records use the manual [templates](../references/templates/records.md). check-progress checks Goal, Stage, Evidence, Last test and Next. Both audit-project and release-check require the [development checklist](../references/workflow/checklist.md), including shared prompts, story and the active genres. Compare prompt versions before reusing a checklist. Review the quality of the evidence separately.

For release-check pass the complete exported directory or a single self-contained package. A directory digest covers sorted relative file names and content hashes, including nested files. Symlinks are rejected. Keep records outside the export. Follow the [candidate procedure](../references/workflow/delivery.md#release-candidate) for release-report.md, the three fresh runs per target and approval. Recheck audit.md and release-checklist.md when the build changes. Both must be complete.

Use file:reports/playtest.md for a local evidence file relative to the working directory. Missing and empty file references fail. Plain text remains a human-reviewed observation, not a validated path. Provide a specific reason for each N/A. Release rows require Verified. The tool cannot judge evidence quality, sign an artifact or authorize publication.

For validate-assets supply a JSON array of records like [{"id":"tile","path":"art/tile.png"}]. Paths are case-sensitive relative to the manifest directory. It checks unique IDs, containment, existence and nonempty files. It cannot infer undeclared dynamic references or detect licensing issues.

simulate-economy uses one initial producer at the given rate per second. Each new producer adds that rate. First price is base and subsequent prices multiply by factor. It buys immediately when affordable without rounding, caps or boosts. Compare outputs to actual rules before drawing conclusions. Exit status 0 means the requested mechanical check passed, 1 means incomplete evidence or invalid data, and 2 indicates argument errors.
