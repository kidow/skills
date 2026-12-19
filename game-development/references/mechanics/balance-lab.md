# Balance Lab

Require a reproducible simulation when **economy, progression or chance is central to the game**. For other games, use it where it helps a decision. Keep [playtest observations](playtest.md) available independently. The dashboard can show observations alone.

## Make one comparison answer a design question

1. Identify the milestone, player policy, horizon and acceptable outcome from the approved [balance targets](../systems/balancing.md). Include an adverse outcome such as an unlucky player still missing a key. Choose a starting state reachable through normal play.
2. Copy actual values from a versioned game data source and check the order of operations against a hand-calculated trace. Use a built-in model only if it represents the decision. Otherwise use a project simulator or replay harness and the import format below.
3. Compare baseline and candidate on the same starting states and seed schedule. Change one parameter at a time. Repeat across relevant cohorts, such as first-time, experienced and returning players. Check a second seed range before acting on a small effect.
4. Compare completion, losses and unfinished trials before comparing timing. A faster median among a shrinking group of finishers can hide a worse experience. Retain the exact input, runtime version, output summary and decision. Replay a typical and a difficult case in the real build.
5. Update the project dashboard and the relevant checklist evidence. Record the current comparison fingerprint where requested. Review a material change under the existing balance and owner play approvals. Dashboard counts alone cannot demonstrate that a target was met.

## Local file

In the project, use `docs/game/balance.json` with a nonempty build ID and at least one entry across `scenarios`, `models` and `observations`. Omit unused arrays. Use only real observations and project values. The following example uses fictional data.

```json
{
  "build": "slice-4",
  "seed": 217,
  "trials": 250,
  "horizon": 30,
  "scenarios": [
    {
      "name": "First key",
      "kind": "drops",
      "baseline": {"chance_bp": 2000, "target": 1, "guarantee": 0},
      "change": {"guarantee": 10}
    },
    {
      "name": "First guard",
      "kind": "encounter",
      "baseline": {"player_hp": 12, "enemy_hp": 15, "damage": 4, "hit_bp": 7500, "retaliation": 2},
      "change": {"damage": 5}
    },
    {
      "name": "Third workshop after returning",
      "kind": "income",
      "baseline": {
        "cash": 0, "rate": 2, "away": 20, "cap": 10, "price": 12,
        "gain": 1, "growth_bp": 20000, "bonus": 3, "bonus_bp": 500, "target": 3
      },
      "change": {"growth_bp": 18000}
    }
  ],
  "observations": [
    {
      "task": "First key, first visit",
      "sessions": 2, "completed": 1, "retried": 1,
      "fun": "Choosing a route felt rewarding.",
      "confusion": "One player mistook a miss for an empty chest.",
      "retry": "One tried the guarded route to test a theory.",
      "next": "Clarify chest feedback and replay the same route."
    }
  ]
}
```

From the game root, check the file with `python3 <skill-dir>/scripts/balance_lab.py docs/game`. Replace the placeholder with the installed skill path. The normal dashboard refresh renders **Balance Lab** and **Playtest Insights**. Follow [delivery evidence](../workflow/delivery.md) to bind the appropriate simulation or observation fingerprint. A matching input fingerprint cannot verify the game binary or imported evidence. Refresh after a relevant rules, build, simulator or evidence change.

## Built-in rules

Provide one changed existing parameter per named scenario. Use integers and basis points, where 10,000 means 100%. For trial index `i` starting at zero, Python's `Random(seed + i)` draws one integer from 0 through 9,999 per step, shared by both variants. A roll succeeds below the threshold. A trial still open after the final step is unfinished.

| Kind | Step and event order | Hand check |
| --- | --- | --- |
| `drops` | Roll once per attempt until `target` successes. A positive `guarantee` forces success on that attempt since the last success, then the counter resets. Zero disables the guarantee. | At zero chance, guarantee 3 and target 2, attempt 6 completes. |
| `encounter` | Each turn the player attacks first. A hit deals fixed damage. A surviving enemy retaliates even on a miss. Enemy HP at zero wins, player HP at zero loses. | 15 HP at damage 4 needs four hits. At 5 it needs three. |
| `income` | Credit `rate × min(away, cap)` once. Each active second adds rate and a possible bonus. Buy at most one upgrade at the current price, add gain to rate, then round the multiplied price up. Stop after target purchases. | Rate 2 and 20 seconds away with cap 10 credit 20. A price of 12 at 18,000 basis points becomes 22. |

All ordinary numeric inputs are nonnegative integers up to one trillion. HP, price and target start at one. Growth ranges from 10,000 to 100,000 basis points. Chance and hit thresholds range from 0 to 10,000. Built-in scenarios require a seed, 1–10,000 trials and a 1–10,000 step horizon. Keep the file within 100,000 bytes, each text field within 400 characters, built-in scenarios within 50 and their count times trials times horizon within one million. Use an external model for larger runs.

Completion change is candidate minus baseline in percentage points. Median, P90 and range use completed trials only and nearest-rank quantiles. Check the first attempt, exact horizon, all-miss, guaranteed-hit and no-completion cases.

## Project-specific simulation

For prestige resets, multiple currencies, conditional loot, equipment synergies, adaptive opponents or long campaigns, run the project's reviewed model locally. Compare viable policies and a likely exploit path. Check each resource ledger, time to next decision, dead ends, power creep and post-reset recovery against the intended pace. Include an offline boundary and a save/restore case where relevant.

Import a compact comparison in `models` alongside or instead of built-in scenarios. Give the reproducible command, paired sample count, seed and horizon, changed rule, both outcome distributions and a project-relative evidence reference. The dashboard displays this as reported text. It never runs commands or fetches evidence. Verify the referenced result independently before marking the check complete.

```json
{
  "build": "slice-4",
  "models": [
    {
      "name": "Prestige after the first campaign",
      "command": "python3 tools/compare_prestige.py --seed 9 --pairs 500 --days 30",
      "seed": 9, "trials": 500, "horizon": "30 simulated days",
      "baseline": "Cost 500. 400/500 reset, 100 unfinished. Median 16 days, P90 27.",
      "candidate": "Cost 450. 440/500 reset, 60 unfinished. Median 15 days, P90 25.",
      "evidence": "tests/results/prestige-slice-4.csv"
    }
  ]
}
```

The example command and CSV stand for project-owned artifacts. Keep command text free of credentials, private paths and user identifiers.
