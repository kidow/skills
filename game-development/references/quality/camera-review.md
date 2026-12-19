# Matched views for a moving scene

For spatial changes compare the same build route before and after. Pin lens or zoom, player height, device scale, viewport, seed, lighting and time. Label mismatched evidence. Use the [visual regression](../testing/visual-regression.md) baseline.

1. Decision distance. At the normal camera, can the player read the destination and threat?
2. Contact. Check the nearest legal grip, foot plant, collision edge or wheel contact.
3. Reverse. Return from the other side. Inspect the exit, backside and occlusion.
4. Awkward but reachable. Test near walls, slopes, narrow passages or overlapping sprites.
5. Real speed. Watch an uninterrupted approach, deliberate miss and recovery. Compare visibility at walking and vehicle speed.

For fixed 2D views substitute opposite movement, screen edges and sprite overlap. For text or UI-only work use focus order, occlusion and the smallest supported layout instead of inventing camera work. At milestones or failure retain only the views needed to explain the issue. Match before and after and state what changed.
