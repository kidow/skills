[![skills.sh](https://skills.sh/b/kidow/skills)](https://skills.sh/kidow/skills)

# Agent Skills

A collection of agent skills for discovering and exploring open source packages and repositories.

## Discovery

- **find-github-repo** — Compare GitHub repositories by verified feature support and maintenance. Check npm package details for JavaScript and TypeScript recommendations.

  ```
  npx skills@latest add kidow/skills/find-github-repo
  ```

- **find-huggingface-model** — Find Hugging Face models for local inference. Compare hardware fit, quantized files, runtime support, benchmarks, and licenses.

  ```
  npx skills@latest add kidow/skills/find-huggingface-model
  ```

## Framework Scaffolding

- **nextjs-route-scaffold** — Scaffolds Next.js App Router route files and route-level SEO metadata for a given path.

  ```
  npx skills@latest add kidow/skills/nextjs-route-scaffold
  ```

- **create-nextjs-specification** — Creates an AI-ready `spec.md` file inside a Next.js `app/` route folder for a given path.

  ```
  npx skills@latest add kidow/skills/create-nextjs-specification
  ```

## Agent Infrastructure

- **setup-harness** — Build agent harness infrastructure (Constrain, Inform, Verify, Correct) on a project step by step. Generates AGENTS.md, configures Claude Code permissions and hooks, scaffolds CI gates, adds doom-loop prevention.

  ```
  npx skills@latest add kidow/skills/setup-harness
  ```

- **perfect-prompt** — Stress-test and refine user prompts until they are specific, unambiguous, and execution-ready.

  ```
  npx skills@latest add kidow/skills/perfect-prompt
  ```

## Communication

- **three-lines** — Compress any content into at most three dense lines for a specific reader, by predicting the three questions they would ask first and answering one per line. Great for sharing a bug fix with a teammate.

  ```
  npx skills@latest add kidow/skills/three-lines
  ```

## Brand & Marketing

- **setup-aeo-geo** — Build a brand's AEO/GEO strategy step by step over a 3-phase roadmap. Measures AI answer share, builds canonical entity definition, scaffolds JSON-LD schema and monthly monitoring assets.

  ```
  npx skills@latest add kidow/skills/setup-aeo-geo
  ```

## Creative

- **game-development** — Guides a game from a blank folder through prototyping, story and level design, production, testing, publishing, and live operations. Includes focused genre guides and optional Python tools for project records and release checks.

  ```bash
  npx skills@latest add kidow/skills/game-development
  ```

- **create-product-demo** — Creates short feature-intro and how-to videos using the real product UI, covering step-by-step draft agreement, filming mockups, natural cursor, typing, and processing waits, and MP4 verification.

  ```
  npx skills@latest add kidow/skills/create-product-demo
  ```

- **image-style** — Converts an existing image into a specific saved style, using a growing library of reusable style prompts with example results.

  ```
  npx skills@latest add kidow/skills/image-style
  ```

- **gpt-image** — Generate or edit images through your ChatGPT subscription (host `image_gen` or Codex CLI with ChatGPT sign-in), saving PNGs to the workspace. Never uses the Images API or an API key.

  ```
  npx skills@latest add kidow/skills/gpt-image
  ```

- **music-production** — Manage one artist’s releases with ACE Music v1 Flash as the default for AI songwriting demos, from lyrics and editable scores through recording, artwork, distribution preparation and review. Includes a local project CLI.

  ```
  npx skills@latest add kidow/skills/music-production
  ```

## Visual Collaboration

- **visualstorming** — Adds an optional HTML-first visual reference for brainstorming with mockups, diagrams, wireframes, and side-by-side visual choices.

  ```
  npx skills@latest add kidow/skills/visualstorming
  ```

- **step-by-step** — Interview the user relentlessly about a plan or design one question at a time, and draw `visualstorming` HTML references when a question needs a UI reference.

  ```
  npx skills@latest add kidow/skills/step-by-step
  ```

## Learning

- **teach-me** — Teach one piece of knowledge at a time about a chosen topic, following a foundational-to-advanced curriculum, advancing only when you ask, auto-saving each lesson as a committed markdown note, adding a diagram to lessons about structure or flow (following the repo's illustration convention when one exists), offering audio pronunciation aids for foreign language topics, and notifying you when a topic is fully covered.

  ```
  npx skills@latest add kidow/skills/teach-me
  ```

- **study-me** — Freely study knowledge already saved in the current repo by extracting as many content-based questions as each note section supports and asking them one at a time, with no grading or scheduling.

  ```
  npx skills@latest add kidow/skills/study-me
  ```

- **review-me** — Review knowledge already saved in the current repo by quizzing one item at a time with spaced-repetition scheduling, keeping all session state in a throwaway dot-folder that is deleted when the session ends.

  ```
  npx skills@latest add kidow/skills/review-me
  ```

- **place-me** — Run a short adaptive diagnostic to gauge how much you already know about a topic before learning it, saving a prose level summary to a git-tracked `levels.md` that teach-me reads and review-me keeps updated.

  ```
  npx skills@latest add kidow/skills/place-me
  ```

## Finance

- **stock-analysis** — Analyze Korean and US stocks across three horizons in Quick, Standard or Deep mode. Compare earnings expectations, investment bank targets, and independent valuations including reverse DCF.

  ```
  npx skills@latest add kidow/skills/stock-analysis
  ```

## Install all skills

```
npx skills@latest add kidow/skills
```
