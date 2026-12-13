# Measurement plan

## Choose per game

Propose a small set of actionable metrics for the genre, audience and release platform. For each, explain which decision it informs, the events needed and the minimum data involved. Compare suitable tools with local playtests or no collection. Include SDK compatibility, cost at expected volume, data destinations, retention and player controls. Ask the owner to approve the tools, metrics and collection scope before installing an SDK, adding tracking or transmitting events. Review automatic collection defaults and applicable player consent requirements separately.

- For level-based games, distinguish starts, failures and completions. Track attempts without a recorded outcome separately from confirmed failures.
- For mobile apps, consider [Google Analytics for Firebase](https://firebase.google.com/docs/analytics) for app and custom gameplay events. For Unity projects compare [Unity Analytics](https://docs.unity.com/en-us/analytics) before adding another SDK.
- For browser games, propose Google Analytics 4 (GA4) first. Use [recommended events](https://developers.google.com/analytics/devguides/collection/ga4/reference/events) such as tutorial_begin, tutorial_complete, level_start and level_end. Send a consistent level_name and set success on level_end. Emit events from game state transitions, including retries, even if the page URL stays unchanged. Check for duplicate events after restart. Use the [retention report](https://support.google.com/analytics/answer/11004084?hl=en) for return visits.
- For Steam, use [Steamworks UTM Analytics](https://partner.steamgames.com/doc/marketing/utm_analytics) for campaign attribution. Measure in-game decisions separately when justified.

Avoid sending duplicate events through overlapping tools. Revisit approval when adding a provider or expanding collection.

Start with a decision, such as whether to revise the tutorial. Define the eligible cohort, denominator, time zone, window and exclusion rules before inspecting results. Prefer local observations for a small prototype. Check [disclosures](../compliance/review.md) before adding collection.

Example funnel: first launch, first valid input, tutorial start, completion, first independent round, voluntary retry. Record build, anonymous session or permitted cohort key, event ID, step and outcome. Define retries and duplicate delivery. Avoid raw chat, credentials and unnecessary identifiers. Validate opt-out, late events and offline replay.

Report tutorial completion as distinct eligible finishers divided by starters within the window. For D1, D7 or D30 specify whether a return means that calendar day or a rolling interval and include only mature cohorts. Compare stage attempts, abandonment, median session duration, crash-free sessions, earned versus spent resources and purchase conversion only when relevant. Pair each finding with an alternative explanation and a follow-up observation.
