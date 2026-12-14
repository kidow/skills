# Selective implementation references

Keep game-development as the sole coordinator. Use the existing brief, approval gates and local task references first. For a technical gap identify the [project engine](engine-detection.md), choose [task IDs](task-routing.md), then consult only needed verified documents under the [priority rules](skill-priority.md). Never load the external router automatically.

From the skill directory, run Python 3 with Git available for external verification. The helpers only report paths and evidence. Substitute actual project paths. No external checkout is required.

- `python3 scripts/detect-engine.py /path/to/game`
- `python3 scripts/resolve-skills.py /path/to/game --task movement platformer`
- `python3 scripts/check-external-skills.py --external /path/to/checkout`

Use an explicit checkout path or GAMEDEV_SKILLS_ROOT. Outputs distinguish candidates from verified files. Read only verified entries needed for the next change. If Git, Python or a matching checkout is unavailable, route manually using local documents and current official documentation. Follow [external review](external-skills.md) for optional setup and updates.
