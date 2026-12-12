# Quality and release evidence

Freeze a candidate ID, source revision, dependency lock, engine and export versions, build steps, artifact hash and target. Rebuild from a fresh checkout or temporary copy. Note any nondeterminism. Exclude debug shortcuts, credentials, private test fixtures and unused assets. Store symbols privately where needed.

| Risk | Exercise | Evidence |
|---|---|---|
| Rules | Automated boundary, simultaneous outcome, invalid input and fixed-seed tests | Case IDs and expected state |
| Integration | Fresh launch, first input, win or failure, retry twice, completion, quit and return | Build-specific capture or observed log |
| Data loss | Upgrade from supported old save, interrupt writes, fill storage, restore backup | Before and after state |
| Platform | Weakest supported device, controllers, suspend, offline, language expansion, reduced motion | Device and settings matrix |
| Stability | Repeat loading, prolonged high-load scene, memory and frame-time trace | Measured values against agreed budgets |
| Delivery | Install the actual exported package outside the editor and rehearse recovery | Artifact digest and test record |

Add entitlement, backend compatibility and moderation cases where relevant. For each failure record reproducible steps, expected and observed outcome, affected audience, owner and retest. Treat startup failure, lost progress, broken required paths, wrong entitlements and unresolved release obligations as blockers. Prioritize other issues by impact and exposure. Never silently mark an unavailable device as tested. A changed artifact needs fresh evidence.

Keep localized strings keyed by meaning. Test substitutions, plural rules, overflow, font fallback, right-to-left layout where supported, subtitles, remappable prompts, contrast and non-audio equivalents. Observe a player completing the first task with relevant assistance enabled.
