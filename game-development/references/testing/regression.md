# Defect reproduction and regression

Use [bug triage](../quality/release.md) for severity and escalation. Preserve the original build, fixture, exact input sequence and expected result. Reproduce on a safe copy. Reduce unrelated actions and identify the earliest divergence before changing code.

Where practical add a failing check at the lowest level that exposes the fault. Run it on the fixed version, repeat the original player route and exercise a neighboring path. For a duplicated reward, include retry after interruption and a genuinely new reward. Keep the evidence linked to the issue.

For intermittent failures report failures per attempt, seeds, scheduling and device. Isolate unstable checks with an owner and next review. Preserve the first failure. A passing retry alone cannot close a defect. Reopen affected checks when the artifact changes.
