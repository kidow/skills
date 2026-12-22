# Multiplayer dashboard records

The local [dashboard command](../../scripts/usage.md) reads docs/game/multiplayer.json and optional docs/game/multiplayer-tests.json. Open Multiplayer or docs/game/multiplayer.html. The page is a snapshot of reported evidence. It does not query Steam, start clients, record conversations or collect analytics. Use only project-owned summaries. Omit names, invitations, network addresses, credentials, private chat and microphone recordings.

## 1. Define the shared experience

New projects begin with `{"play":"pending"}`. Record the agreed scope during planning. A single-player game can use `{"play":"solo","reason":"Single pilot campaign with asynchronous cloud saves"}`. Online services retain their [existing checks](../workflow/delivery.md). Projects without either record keep their previous checklist. Adopt the file when reviewing an existing multiplayer game.

Example for an online salvage prototype. Replace all sample decisions with the game's actual rules. Missing design notes stay open.

```json
{
  "play": "online",
  "players": [2, 4],
  "modes": ["cooperative", "extraction"],
  "steam": true,
  "entry": "private",
  "voice": "off",
  "spectators": true,
  "rules": "Guide and carrier bank only supplies that reach the exit. Either can call for return.",
  "flow": "Private room, ready, depart, return, settle once and offer rematch. Restore the last checkpoint on host exit.",
  "communication": "Context pings for danger and return. Downed players can signal once. Spectators cannot ping.",
  "architecture": "One player hosts. Steam networking connects guests. The host owns the timer, items and extraction result.",
  "replication": "Replicate item ownership on revision changes. Send movement at a measured rate. Keep undiscovered rooms private.",
  "operations": "Four seats per host. Measure host upload at capacity. No rented compute planned for the private test.",
  "steam_plan": "Test Steam lobbies and relay first. Revisit a trusted service only if rewards become competitive."
}
```

- play is local, online or hybrid. Hybrid offers both connected and couch play. Document simultaneous local seats on network clients in the rules and test the combination. Set delivery.json online to true for online or hybrid play.
- players gives minimum and maximum **shared** seat counts, both integers at least two. Use the actual multiplayer minimum even if solo is also supported. List each applicable [mode ID](index.md) once using its filename stem. Include local-multiplayer for local or hybrid. For a private online camouflage game use pvp, asymmetric, party and hide-and-seek together.
- Set steam and spectators to booleans. For Steam include steam_plan with the features evaluated, limits and the least expensive viable option. The Steam test covers selected platform features. Local-only Steam builds need no networking tests.
- For online and hybrid choose entry private, direct, browser or queue. Use the most demanding supported entry and exercise all entry paths. Include architecture, replication and operations. Use the latter to summarize measured and expected load, currency and period, price assumptions and triggers for changing the plan. Reuse [cost analysis](costs.md).
- Use voice off, party, team, proximity, radio or custom. Describe combined channels and fallback in communication. Local-only games omit entry and set built-in network voice off. A room browser, queue or built-in voice triggers safety review. Include safety in the communication review for all other supported channels.

## 2. Record actual tests

Export a compact JSON array from the approved local test harness or update it from observed runs. Do not register an example as proof. A single run can cover several checks only if each was exercised. Keep one current result per ID. On a rerun split the previous coverage and recheck the remaining record, or replace its complete batch. Preserve failures and milestone captures separately. Use the exact displayed IDs without the mp. prefix.

```json
[
  {
    "covers": ["human", "mode.cooperative"],
    "build": "prototype-3",
    "players": 2,
    "humans": 2,
    "setup": "processes",
    "passed": true,
    "observed": "Both players changed their return decision after a danger ping. Swapped roles on replay.",
    "feedback": "The rescue felt tense. Both missed the exit signal and wanted a retry. Retest a clearer cue."
  },
  {
    "covers": ["network", "sync"],
    "build": "prototype-3",
    "players": 4,
    "humans": 0,
    "setup": "processes",
    "passed": true,
    "conditions": "Four scripted seats, two-minute simulated relay impairment. p95 RTT, observed loss and aggregate outbound traffic.",
    "metrics": {"rtt_ms": 84, "loss_pct": 1.2, "kbps": 290, "tick_ms": 8},
    "observed": "After a delayed pickup both views converged to one carrier."
  }
]
```

| Check IDs | Evidence to collect |
| --- | --- |
| human | At least two real participants, their feedback and the resulting decision. One human driving two clients cannot pass. |
| mode.ID | One result per selected mode. Follow the linked mode's trial, role swaps and stopping criteria. Use couch for local-multiplayer. |
| balance | Add a balance summary with counts, outcomes by role or team, early exits and sample size for each group size. Flag insufficient data. |
| join, sync, recovery, network | Use independent processes or devices. For network add conditions, measured rtt_ms, loss_pct and kbps. Optional tick_ms and recovery_s are observations. Compare to project budgets before marking passed. |
| queue, safety, voice, spectator, steam | Only the selected features. Record negative paths, permissions and player-visible outcomes alongside the normal path. |
| release-online, release-local | Record an installed run on separate connected devices or real local seats respectively. Include project-relative evidence, the current build matching progress.md Version and quality.json current.build, and sha256 matching current.sha256. Hybrid needs both. |

Use setup simulation for bots in one process, processes for independent local clients, devices for distinct connected devices and couch for real local seats. Count actual humans separately. For asynchronous games use the participating players and the ordered action history. Use a project-relative evidence file for milestone traces and package tests. Do not use generated pages, self-referential records or private data as evidence.

For optional role comparisons include an outcomes array on a run, for example `[{"role":"Guide","starts":20,"wins":11,"exits":2}]`. The page divides each count by starts and shows the sample size. Define wins and exits consistently for the cohort in balance. Report a salvage team success once per eligible role, never add these per-role counts to claim independent team results. Compare the same map, seat count and rules before attributing a gap to a role. Empty observations are not zero wins.

## 3. Review the result

Refresh the dashboard. Resolve missing prerequisites. After inspecting the run and its evidence copy the displayed digest into that run's reviewed string and refresh again. Never automatically sign a test based on file presence. The digest binds the recorded run, relevant design decisions and attached file bytes. It is a freshness check, not proof of participation. Repeatedly changing a cost estimate need not reopen human play. A changed candidate requires fresh package results. Report untested configurations explicitly.

Review the same mp.* rows on the project checklist. Fix the source record instead of adding manual checklist overrides. A failed attempt stays open. A missing candidate can show Later during development, but full audit, release and community checks require resolution. Keep each input file under 100 KB. On a scope change remove obsolete runs from the current summary and retain any required history with other project evidence.
