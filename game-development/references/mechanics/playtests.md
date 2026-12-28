# Playtests and the ten development questions

Use the [ten questions](../../SKILL.md#ten-questions-for-every-game) as design prompts, then look for evidence against each prediction. These are a synthesis for development, not a validated psychometric instrument. Never calculate a fun score, infer enjoyment from session length or set a universal replay threshold. The page counts reviewed questions.

## When to ask

Use the existing discovery.json phase. Earlier checks stay active. A known blocker always surfaces, even when its question is scheduled later.

| Stage | Focus | What to do |
| --- | --- | --- |
| Discovery | 1, 4, 9 | Predict the action people will enjoy, the choice they will face and the feeling they should remember. Put the riskiest assumption in discovery.json. Leave untested questions for play. |
| Prototype | 1 core, 2 discovery, 3 control | Run the smallest loop without coaching. Observe an optional repeat, first deliberate action and an input boundary. |
| Vertical slice | 4 choice, 5 failure, 6 mastery | Change a cost, observe a setback and replay at equal power. Ask what the player would do differently. |
| Production | 7 curiosity, 8 repetition, 9 memory | Compare first and familiar encounters. Invite unaided recall after play. |
| Release | 10 volition and all earlier questions | Offer a genuine stopping point. Check all ten against the intended audience and shipping experience. |
| Updates | 8 and 10 plus affected questions | Compare the same scene and input before and after one change. Preserve unaffected findings with reasons. |

A candidate SHA-256 in quality.json, missing phase information or a release check brings all questions into scope. Future unanswered questions appear as Later and do not enter current progress. Keep applicable questions visible when human evidence is unavailable. Continue independent work.

## One play session, several findings

- Choose a scene, a prediction and a contrary observation before changing the game. Prepare the exact build and a neutral task using the [playtest method](playtest.md). Run automated controls and boundary checks first. Do not read the ten questions aloud as a leading survey.
- Observe first. Ask the player to reconstruct a moment, their expectation, what changed and why they continued or stopped. Preserve a negative response. Separate player accounts from observed behavior and the team's interpretation.
- Use the existing [owner handoff](../workflow/playtesting.md) to cover fun, confusion and retry. A real tester can supply findings. Only the owner can approve the core direction. A verified row never grants that approval. Keep independent multiplayer and release gates.
- Keep aggregate human sessions in [balance.json](balance-lab.md). The page reuses Playtest Insights without simulation results. Never include names, raw chats, contact details or recordings in summaries. Retain one current finding and a short before/after comparison per question. Follow the existing evidence policy for major failures.
- In an incremental game preserve intrinsic progression and isolate side rewards. In horror look for intended tension and recovery. For a finite story observe a voluntary next chapter or meaningful closure. For a party game observe real people and ask separately. For a sandbox test expression. If no meaningful test fits, explain why. No retry opportunity is not a negative vote.

## Local records

Maintain the checks object in docs/game/playtests.json. Use these exact IDs in order: core, discovery, control, choice, failure, mastery, curiosity, repetition, memory, volition. Use dashboard links such as play.core to locate a row. The dedicated JSON is the source for these rows. Do not duplicate them in checklist.md. Example only:

```json
{
  "checks": {
    "core": {
      "build": "v2",
      "source": "owner",
      "scene": "First bridge without bonus coins",
      "observed": "Returned voluntarily to try the shorter route",
      "feedback": "Enjoyed timing the risky jump",
      "decision": "keep",
      "reason": "The jump itself motivated another try"
    },
    "discovery": {
      "decision": "block",
      "scene": "First bridge",
      "observed": "Two newcomers stopped before noticing the exit",
      "next": "Change the exit silhouette and test with new players"
    },
    "failure": {
      "decision": "exclude",
      "reason": "The free drawing mode has no failure state or loss of progress"
    }
  }
}
```

Use coherent examples from the actual game. A completed finding requires build, scene, source, observed behavior, reason and decision. For owner or tester include feedback in the player's own terms. A short reference to the exact task and relevant finding in Playtest Insights suffices. If relying on that record, also set session to its displayed playtest digest and match the observed build. Changed or missing linked observations reopen the question. Only control accepts runtime alone for a directly measured input contract. If perceived feel is unclear, obtain a human account.

| Decision | Rule |
| --- | --- |
| keep | The observed result supports the design. Give the reason. |
| block | Core appeal or progress is impaired. Keep the row red, record the issue and propose one retest. Ask the owner before changing direction. |
| fixed | Replace block only after replaying the affected scene. Include before, change and the new observed result, build and required feedback. |
| minor | A limited preference or low-impact concern can proceed with evidence, reason and a concrete next action. Never downgrade a core issue to pass. |
| exclude | Explain why this question cannot apply under confirmed scope. Ask if ambiguous. Missing time, people or equipment does not qualify. |

Match build to the Version in progress.md, falling back to quality.json current.build. For unchanged behavior on a newer build retain build and add reviewed_for with the new version and reuse with the impact analysis. Reopen affected findings instead. Recheck release-critical paths, candidate package and owner approval under the existing release policy. Run the normal [dashboard refresh](../../scripts/usage.md#playtests) and inspect the links and outstanding findings.

## Sources for choosing the next experiment

| Questions | Design evidence and application |
| --- | --- |
| 1, 2 | [Mark Rosewater, Magic](https://magic.wizards.com/en/news/making-magic/playtesting) separates initial excitement from balance. [Valve, Half-Life](https://www.gamedeveloper.com/design/the-cabal-valve-s-design-process-for-creating-i-half-life-i-) observes without hints. [Nintendo, Super Mario](https://iwataasks.nintendo.com/interviews/wii/nsmb/1/4/) uses layout to teach. Try one uncoached interaction. |
| 3, 4 | [Maddy Thorson, Celeste](https://www.maddymakesgames.com/articles/celeste_and_forgiveness/index.html) suggests testing near misses. [Sid Meier, Civilization](https://www.gamedeveloper.com/design/gdc-2012-sid-meier-on-how-to-see-games-as-sets-of-interesting-decisions) motivates comparing decision frequency and cost. |
| 5, 6 | [Riot, League of Legends](https://www.leagueoflegends.com/en-us/news/dev/quick-gameplay-thoughts-may-14/) and [Subset, Into the Breach](https://media.gdcvault.com/gdc2019/presentations/Into%20the%20Breach%20Postmortem%20Final.pdf) motivate clearer threats. [Raph Koster](https://www.raphkoster.com/2025/11/03/game-design-is-simple-actually/) motivates separating learned skills from upgrades. |
| 7, 8 | [Nintendo, Mario Wonder](https://www.nintendo.com/my/interview/aqmx/index.html), [Mega Crit, Slay the Spire](https://www.gdcvault.com/play/1025731) and [GameFlow](https://ojs.aut.ac.nz/journal-of-creative-technologies/index.php/JCT/article/view/16) suggest testing surprise and sustained challenge separately. |
| 9, 10 | [thatgamecompany, Journey](https://thatgamecompany.com/thatgamecompany-marks-20-years-of-emotional-storytelling-through-play/) motivates an emotional target. Compare [PXI dimensions](https://playerexperienceinventory.org/instrument) and [voluntary continued play](https://selfdeterminationtheory.org/wp-content/uploads/2020/10/2006_RyanRigbyPrzybylski_MandE.pdf) with what people report. |
