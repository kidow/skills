# In-game language QA

Run the [test strategy](../testing/index.md) against a specific build and locale. Supply a safe save, scene ID or route to reproduce each risky branch. Use [report fields](templates/review-report.md) in the current QA log.

1. Check the packaged build for missing strings, unintended fallback, fonts, clipped prices, controller prompts, subtitles and text embedded in art. Switch language, interrupt, reload and verify saved state.
2. Have a bilingual reviewer compare intent, omissions, terminology, register and hidden knowledge with source context. Separately ask a fluent target player to complete the task without seeing the source or solution. Record actual interpretation before explaining the intended one.
3. Exercise mutually exclusive routes, skipped dialogue, altered relationships, variable names, boundary values and long lines. Check journals, accessible labels, previews and achievements for spoilers. Verify spoken timing and caption readability at gameplay speed.
4. Treat misleading purchases, data loss, blocked progression and decisive spoilers as release blockers for the affected locale until resolved. Prioritize other issues by player impact. Reproduce, fix and replay the original route and an adjacent one.

When reviewers or devices are unavailable, perform remaining checks, record gaps and keep human or runtime status unverified. Ask only for the missing milestone decision. Never claim complete localization from key coverage alone.
