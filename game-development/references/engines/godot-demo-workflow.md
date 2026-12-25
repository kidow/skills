# Use official Godot demos selectively

Run the [local finder](../../scripts/godot_demos.py) from the skill directory. It reads a bundled [JSON snapshot](godot-demo-index.json) without network or engine access and returns up to five matches by default. Search terms are combined. Try a broader term or consult the [topic directory](godot-demos.md) if there is no match. Use project paths as IDs because titles can repeat.

    python3 scripts/godot_demos.py "rebind" --mode web
    python3 scripts/godot_demos.py --topic multiplayer --mode local
    python3 scripts/godot_demos.py "C# pong" --limit 2
    python3 scripts/godot_demos.py "duplicate keyboard" --trial interaction
    python3 scripts/godot_demos.py --trial blocked --topic multiplayer
    python3 scripts/godot_demos.py "diagonal seam" --play input
    python3 scripts/godot_demos.py --trial interaction --play limited

## Read the screen check

Start with the [screen checks](godot-demo-play.json). Each entry describes the attempted interaction, visible result and one idea to try in a game. Use `--play` to narrow the results. The [engine trial](#read-the-trial-record) follows the same project path but may exercise a different path through the code. Check both when a claim matters. A query prioritizes an exact phrase before looser matches.

| Screen check | Count | Scope |
|---|---:|---|
| input | 107 | An input produced the described visible change. A preset change only confirms the settings or image observed. |
| limited | 15 | Only a substitute, setup screen or part of the interaction could be checked. Read the missing condition. |
| observed | 5 | An effect, scene or automatic exchange without an established response to player input. |
| blocked | 13 | The intended interaction needed hardware, an editor or another runtime. |

The agent inspected the live game view, chose inputs from the screen and compared the next visible state. Local sessions used disposable copies of the catalog revision on macOS with Godot 4.8 or Godot .NET 4.7. A temporary bridge displayed viewport frames and relayed keyboard and pointer events to Godot. No game handlers were called to obtain these screen results. This method samples the rendered view and bypasses some native window and device behavior.

- The two navigation mesh chunk demos and 3D IK used the relayed cursor in place of the OS cursor query. Repeat with native input before using their targeting logic. AStarGrid2D and GD Paint were confirmed in the [official web gallery](https://godotengine.github.io/godot-demo-projects/). The graphics tablet check used both routes. The live web revision is unknown.
- Local sessions used dummy audio. Judge only visible controls, beat indicators and note feedback. Check sound, latency, performance, HDR, accessibility technology, real touch or controller input and XR on the intended hardware. No microphone recording or purchase was made.
- Network sessions used loopback and isolated processes or panels. In Bomber the score order differed between peers. Compare player IDs and changes to the same tiles. Recheck authoritative state, disconnects, latency and human play separately.
- For the WebRTC retry, [Godot WebRTC native 1.2.2](https://github.com/godotengine/webrtc-native/releases/tag/1.2.2-stable) ran in temporary desktop projects. Headless import aborted after registering the extension, so verify editor compatibility separately. The minimal demo exchanged greetings automatically despite the on-screen installation reminder. The signaling demo used a loopback listener and an empty external ICE server list. Join with the host room code, check both peer lists and ping in both directions. This does not test NAT traversal or relay service.

### Use the observation

1. Choose one behavior worth copying. For `viewport/dynamic_split_screen`, walk apart until the seam appears and regroup until it disappears. Test oscillating near that threshold in the actual game. A single split misses half the transition.
2. Follow a player path through the visible controls and wait for the response before choosing the next input. For `2d/role_playing_game`, distinguish inspecting a key from picking it up. After fleeing, check the map position and whether the encounter immediately triggers again.
3. Check a surprising outcome against the source. In `gui/input_mapping`, two opposite actions accepted L and Escape became a binding. Decide how cancellation and duplicate keys should work in this game before adopting the pattern.
4. Keep failed attempts and untested aspects explicit. A successful engine call cannot establish that the player can reach the control. When a required device is missing, finish independent work and leave the affected project row open.

## Read the trial record

The [trial ledger](godot-demo-trials.json) pairs each of the 140 project paths with an entry scene, relevant scripts or shaders, the attempted action, observed result, one adaptation idea and one project test. Search only for the current feature. A query can match proposed improvements. Check the result before claiming a capability.

| Trial | Count | What the observation supports |
|---|---:|---|
| interaction | 107 | An engine input, control signal or direct handler call produced an observable response. Read the action to see what was exercised. |
| web | 1 | A live browser interaction with input mapping, plus a separate local check. The live build revision was unknown. |
| observation | 5 | Automatic behavior or rendered content, without evidence of an input causing it. |
| partial | 18 | Only part of the intended behavior could be examined. Check the recorded gap. |
| blocked | 9 | Eight OpenXR startups and one native WebRTC exchange could not proceed. Treat adaptation ideas as source-based hypotheses. |

The local trials used disposable copies of [64e8cd6dd1](https://github.com/godotengine/godot-demo-projects/tree/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e) on macOS. Standard projects used Godot 4.8. Managed projects used Godot .NET 4.7 with .NET 8. A temporary observer compared scene state before and after actions at a fixed 60 FPS. It could invoke control signals directly, bypassing hit testing and focus. Network trials restricted listeners to loopback and used local peers, including an alternate chat port. XR startup was retried with project defaults. No commerce, microphone capture or external session was tested.

Read `probe` as shorthand for the local sequence, never as executable code. A plus separates steps. `hold` injects an action, `key` a keyboard event, and mouse, drag and touch steps use synthetic events. `b`, `down`, `opt`, `tab`, `slide` and `text` drive controls or signals. Named probes such as `route` and `drop` inspect handlers directly. Wait values count frames, sleep values are milliseconds and sync steps allow local peers to poll. Host traces summarize only one side. A new trial should reproduce the action in the visible game with real controls.

For 50 projects a separate rendering pass sampled small viewport images. `frames` counts samples in the recorded pass, including retries where needed. Samples cannot certify visual fidelity, GPU cost or a particular effect. Zero means no sampled frames. Audio used dummy output, so playback flags and analyzer data cannot establish sound quality or timing. Short runs sometimes produced shutdown warnings. No trial certifies clean teardown, export readiness, licensing, physical input, multiplayer fairness or fun.

### Turn a result into a design decision

1. Describe the player action and a visible success condition. Inspect the listed scene and scripts at the selected commit. Keep only the needed mechanism and identify dependencies and failure paths.
2. Compare with direct implementation. For example, the split-screen handler allowed the same key on two viewports after a profile change. Decide whether the game needs exclusive assignments, then test both profiles with actual avatars. A changed selector alone proves only a UI state.
3. If a trial is partial or blocked, state the missing setup, run the smallest available substitute and leave the target check open. For a different revision repeat the behavior before relying on it. Never promote a reference observation to a project pass.
4. In the project record the actual input, state change, recovery and export evidence. Keep comparison candidates out of required checks. Do not add all 140 demos to a game's inventory.

## From reference to decision

1. State one observable behavior, target platform, engine version and renderer. Select one or two examples. Compare the [upstream source](https://github.com/godotengine/godot-demo-projects) to the installed stable engine. Master follows development. Check branches, release tags and history for a compatible commit. Never upgrade the game just to load an example.
2. Read the chosen README before running. For a listed [web demo](https://godotengine.github.io/godot-demo-projects/) try the specific interaction and note what happened. The website tracks master and can differ from the pinned source. Some examples need a particular device, build, editor or network configuration. Record unavailable checks honestly. Never use browser performance to certify desktop performance.
3. Inspect project.godot, main scene, scripts, signals, input mappings, autoloads and dependencies. Follow [isolated import checks](godot-imports.md) before opening downloaded projects. Keep the working copy outside the shipping tree. Compare a minimal direct implementation and any existing add-on. Explain why the selected approach fits this project.
4. Apply the project's [reuse decision](godot.md). Keep design inspiration distinct from copied or adapted files. Preserve license notices for source reuse and verify media, fonts and dependencies separately. Record the exact revision used even when it differs from this catalog. Do not assume every bundled asset uses the repository's MIT terms. Keep owner decisions for architecture, save changes and rights exceptions.
5. Verify the behavior in the actual game with a neighboring failure case and an exported build. Record [library and checklist evidence](../../scripts/usage.md#official-godot-demos). Recheck changed source, notices, engine and target. Report which evidence came from a demo and which from the game.

## Example decisions

| Task | Start with | Project test |
|---|---|---|
| Rebind a key | gui/input_mapping and misc/joypads | Rebind, introduce a conflict, reconnect the device and restart. |
| Save a character | loading/serialization | Load an old save and recover from interruption. Use loading/runtime_save_load for external file I/O. |
| Local co-op | viewport/split_screen_input and viewport/dynamic_split_screen | Separate players' input and cross the camera split threshold twice. |
| Network sessions | networking/multiplayer_bomber or networking/multiplayer_pong | Run two peers locally. Check authority and disconnect behavior. Test actual Steam services separately. |
| Heavy combat | 2d/bullet_shower | Compare the same seeded workload with the current approach. Check gameplay equivalence and frame times. |
| Turn-based RPG | 2d/role_playing_game | Trace dialogue to battle and back. Verify state after an interrupted turn. |
| Accessibility | gui/accessibility and gui/pseudolocalization | Verify focus and expanded strings in the game's real menus on target. |

## Maintain the snapshot

Refresh both ledgers and the index together. Check every scene and script relative to its upstream project directory. Repeat affected probes and visible interactions on the new revision and record limitations or failures instead of carrying results forward. Reconcile counts and run the Godot asset tests. Keep temporary runners, copied projects, machine data and local logs outside the skill.

Use a complete recursive tree of a selected upstream commit. Include every directory containing project.godot, including plugins itself and language variants. Match exact relative paths against the web gallery links. Read each changed README for scope, language and renderer. The topic, search keywords and suggested checks are editorial guidance. Keep omitted language information unspecified. Reconcile additions, removals and renamed IDs with existing project records before updating the directory, snapshot and count tests together. Normal game dashboard refreshes never fetch or execute a demo.
