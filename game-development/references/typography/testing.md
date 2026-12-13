# Typography acceptance

Use [targeted tests](../testing/targeted.md) for a role change. Trace a shared file, atlas, style or fallback change to every affected screen family. Compare against the approved typography and check the exported artifact before release.

1. Validate file identity, weights, required characters, fallback resolution, license evidence and notices. Check the actual runtime face even if the label looks plausible.
2. Exercise a long title, a dense paragraph, a narrow action, the largest changing value and captions where present. Include focus, disabled and error states. Check clipping, bad breaks, overflow, lost signs, jitter and missing marks.
3. Capture the smallest target, maximum text scale and representative gameplay motion. Compare the same rendered frame using [visual regression](../testing/visual-regression.md). Verify recognition with human readers for critical or unfamiliar designs.
4. Test cold load, missing assets, late fallback, offline startup and supported language changes. Compare frame timing and atlas growth. Verify credits and notices in the distributed build.

Record build, device, screen, role, actual face, string, expected result, observation and evidence using [test records](../testing/strategy.md). Keep missing coverage open. Restore unintended drift before closing the change. Escalate ambiguous changes to the approved reference.
