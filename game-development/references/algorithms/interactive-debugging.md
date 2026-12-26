# Compare exported runs

Use the project test harness, engine debug view or a development-only instrumented build. Record player-visible expectations before running the algorithm. Export representative inputs and results from the real implementation. Do not execute arbitrary project scripts during dashboard refresh. Keep credentials, player identities and private telemetry out of captures.

## Register systems

Apply the [scope test](index.md) first. Include only systems critical to rules, fairness or performance. Describe the consequence of a failure in rule.

Maintain docs/game/algorithms.json. Each system produces one checklist row. An empty list requires a specific reason in excluded, for example `{"systems":[],"excluded":"Fixed target drill with no navigation, random rewards or generated map"}`. Never exclude a failed system. Keep IDs unique and stable.

```json
{
  "systems": [{
    "id": "pursuit",
    "rule": "Guards cannot cross a locked gate",
    "comparison": "Engine traversal mask versus custom BFS on identical doors",
    "decision": "Keep the engine mask to share collision updates",
    "budget": "Peak 64 guards, p95 below 2 ms on minimum device",
    "observation": "Recorded open and closed gate replays agree with the overlay",
    "export": "docs/game/captures/pursuit.json"
  }]
}
```

After reviewing a passing run, expand Review fingerprint and record the displayed value in that system's reviewed field. Refresh to confirm. Never auto-approve by copying a digest. Changes to the record or capture require review again. Re-export on version change. Keep only compact representative runs and failure evidence.

## Engine export

Write a project-relative local JSON file per system. The following example shows the structure only. Replace the example origin with game only in an exporter that actually records gameplay. Use the exact Version from progress.md as build and a stable system ID. Export 2–32 distinct cases in at most 2 MB. Include a normal input and a failure or boundary scenario. A correctly rejected illegal move can pass.

```json
{
  "origin": "example",
  "id": "pursuit",
  "build": "demo-1",
  "cases": [
    {"input":"Gate open, spawn A", "result":"Cost 2", "performance":"0.4 ms", "passed":true,
     "legend":"S start, > step, G goal", "grid":[["S",">","G"]]},
    {"input":"Gate shut, spawn A", "result":"Unreachable, idle fallback", "performance":"0.2 ms",
     "boundary":true, "passed":true, "legend":"X closed gate", "grid":[["S","X","G"]]}
  ]
}
```

Use one optional chart per case. Use rectangular grid arrays up to 64 by 64 with short symbols for directions, blockers and visible cells or integer intensities from 0 to 100 for traffic and terrain. For histogram or timing comparisons use bars such as `{"baseline":14,"candidate":8}`, a common positive scale such as 20 and a legend with units. Preserve identical normalization and bin edges across compared outputs. Keep exact raw counts in the game test archive. Include seed, device, population, test command and relevant parameters in input or observation.

## Inspect

Open Algorithms from dashboard.html. Change capture A or B to compare results offline. This selects saved runs only. Use a fresh game run to test a new input. Compare against independent expected results, actual visual feedback and target performance under load. Record passing evidence only after observing the outcome. An educational implementation, hand-authored example or self-reported flag cannot establish correctness. The dashboard checks metadata and changes, not the authenticity of an export.
