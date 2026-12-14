# Upstream review and pin

[Reviewed tree](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/88cd631ecabee53d1a5d0bdb3e05bfab095249a8) by Abhishek Barali and contributors. See upstream [Apache-2.0 license](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/88cd631ecabee53d1a5d0bdb3e05bfab095249a8/LICENSE) and [NOTICE](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/88cd631ecabee53d1a5d0bdb3e05bfab095249a8/NOTICE). This integration maps identifiers to local files. It does not redistribute the upstream package. Recheck licensing and preserve applicable notices before copying material.

## Coverage

The [manifest](../../scripts/skill_routes.py) covers the 79 base documents below and [10 optional specialists](specialists.md) from four independently pinned repositories. Static review and routing tests do not certify third-party examples or scripts.

- 50 engine references: Godot 16, Unity 9, Unreal 6, web 6, Ebitengine 1 and other engines 12 including Roblox 8. Prefer these for implementation specifics. Verify engine major versions, renderer, input backend and export target.
- 15 disciplines: complement local guidance with concrete camera, shader, physics, AI and input patterns. Treat art, UI, audio, saves, levels and performance as overlapping guidance subject to project rules.
- 9 genres: use the local genre baseline first. Platformer, tower defense and visual novel have dedicated local routes. Select remaining genres by active mechanics.
- 5 workflows: documentation, game jams, prototypes and two publishing targets. Extract only missing technical detail. Keep owner gates and delivery evidence local.

## Optional checkout

Use an existing trusted Git checkout at the exact manifest PIN. If a real gap remains, offer a separate checkout of the reviewed commit without enabling global auto-discovery. Do not install, fetch, reset or update on routing. A copied skill directory without Git provenance stays unavailable. The checker compares each SKILL.md file to its committed blob. It does not attest helper files, linked examples or executable safety.

The skill folders contain 14 Python helpers. Inspection candidates include Unity project and build reports, Godot and Defold checks, asset reports, document and Steam validators, jump and wave calculators and an Ebitengine checker. Preview creation, game scaffolding and macOS packaging can write outputs or invoke programs. Apply [review rules](skill-priority.md) to all helpers, inline commands and other language examples.

When proposing an update, compare the upstream router, full ID inventory, support files, version notes, permissions, license and notices. Review changed behavior, revise the manifest and pin together, rerun local tests and verify the checkout. Reject changed or absent files individually. A version mismatch disables the entire external source.
