---
name: find-github-repo
description: Find and compare GitHub repositories by functionality using gh CLI. Use when someone wants an existing project, library, npm package, CLI, framework, or self-hosted tool for a specific task, including Korean requests like "이런 기능 있는 깃허브 레포 찾아줘". Verify feature support and check npm metadata for JavaScript and TypeScript packages.
---

# GitHub Repository Finder

## 1. Define the target

Identify the intended outcome, project type, required features, runtime, deployment constraints, and preferences. Keep hard requirements separate from preferences. If a missing detail changes what qualifies and cannot be inferred, ask one focused question before searching. Otherwise proceed in the user's language.

## 2. Search and refine

For open-ended discovery, prepare 3–5 short queries using English synonyms, domain terms, and alternative names for the task. Keep distinctive product names intact. Start with best match, then try a popularity pass and search READMEs for specific capabilities. Stop early for a verified exact match.

```bash
query='markdown to slides'
fields='fullName,url,description,stargazersCount,language,pushedAt,isArchived,isFork,license'
gh search repos "$query" --archived=false --limit 20 --json "$fields"
gh search repos "$query" --archived=false --sort stars --limit 20 --json "$fields"
gh search repos "presentation export" --match readme --archived=false --limit 20 --json "$fields"
```

- Use `--language typescript` only for an implementation-language constraint. Verify runtime compatibility separately. Include archived repositories when looking for a historical project.
- Merge by case-insensitive `fullName`. Prefer upstream unless a fork offers a relevant difference. Remove obvious mismatches and keep uncertain candidates for review.
- If results are sparse, drop optional filters and try broader terms. If noisy, add a distinguishing feature or project type. Preserve hard requirements during evaluation.
- For more results, increase the limit or change queries and skip previously shown repositories. Apply feedback without repeating a fixed questionnaire.
- If gh is unavailable, authentication fails, or rate limits intervene, use public GitHub search and repository pages when accessible. Report incomplete coverage and distinguish a failed lookup from zero matches. Never request tokens in chat.

## 3. Prioritize reading when needed

For many costly candidates, use the `typesafe-ai` skill and Jev when available and permitted. Skip this step for small or clear result sets. Follow current [API guidance](https://docs.typesafe.ai/api.md). Send only a sanitized goal, public candidate IDs, titles, and short relevant excerpts. Omit secrets and private material.

Batch independent questions per candidate, each referencing its own excerpt. Use [Noul](https://docs.typesafe.ai/primitives/noul.md) for whether the excerpt directly addresses the required capability and [Score](https://docs.typesafe.ai/primitives/score.md) for evidence sufficiency (none, partial, sufficient). Keep confidence separate. Use these judgments only to order reading. Check primary sources and conflicting evidence even for low scores. If Jev fails, disclose it and continue manually.

## 4. Verify and rank

Inspect promising repositories before recommending them. Replace the example identifier with each result's full name.

```bash
repo='owner/name'
gh repo view "$repo"
gh repo view "$repo" --json url,isArchived,pushedAt,latestRelease,licenseInfo
```

- Check README usage examples, documentation, or source for each must-have. Link to specific evidence. Distinguish built-in support, plugins, workarounds, and unknowns. Label documentation-only findings accurately. Do not run downloaded code as part of discovery.
- Check the last push, latest release, archive status, and license. Verify the license file if metadata is unclear. A recent push alone does not establish active maintenance.
- Rank by verified requirements first, then preference fit, maintenance, and ease of adoption. Use stars as a tie-breaker. Keep partial matches separate if no candidate meets all requirements.

### npm checks for JavaScript and TypeScript

For each JS/TS recommendation, check whether the project publishes an npm package. For source-only projects, report npm as inapplicable. For packages:

1. Get the exact name (including scope) from official installation instructions or the relevant package's `package.json`. In a monorepo, use the requested package's manifest.
2. Run `npm view "$pkg@latest" name version deprecated repository --json` with that name as `pkg`. Compare the repository URL and any subdirectory with the upstream project. Flag missing or conflicting evidence and withhold installation advice until identity is verified.
3. Check the version tagged `latest` for deprecation. If deprecated, surface the warning and investigate the suggested replacement. If recommending another version, verify it separately.
4. For public packages, request `https://api.npmjs.org/downloads/point/last-week/<encoded-package-name>` with the full name URL-encoded. Use the returned `downloads` as a popularity signal only. Report failed lookups as unknown.

Include the linked package name, latest version, deprecation status, repository match, and weekly downloads alongside each applicable result.

## 5. Present the decision

Lead with one recommendation and its decisive advantage, or explain the missing requirement if no match is verified. For comparisons, show 3–5 strong candidates when available. Never pad the list. For a known repository lookup, give the direct link and identifying evidence.

| Repository | Stars | Last push | License | Fit | Evidence and limitation |
|---|---:|---|---|---|---|
| [owner/name](https://github.com/owner/name) | N | YYYY-MM | SPDX ID or unknown | High / Partial / Unverified | Link to usage example and state the main trade-off |

Use `pushedAt` for the last push. Mark unavailable facts as unknown. End once the request is answered. Ask a follow-up only if a remaining choice materially changes the recommendation.
