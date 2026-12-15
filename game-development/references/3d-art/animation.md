# Animation and gameplay handoff

Use [motion direction](../production/motion.md) to choose key poses and timing. Reuse the project clip naming and event convention. Capture at normal speed and inspect critical frames individually.

1. Define entry, contact, recovery, cancel windows and exit state. Record clip range, frame rate, intended duration, loop behavior and gameplay event ownership. For a door, align passage availability with measured clearance.
2. Choose one movement authority per action. For root motion compare displacement and heading over the full clip. For in-place locomotion compare controller travel to planted foot displacement. Test slopes, turning and transitions.
3. Sample constrained motion on an export copy. Check the loop boundary for duplicate holds, discontinuities and repeated events. Verify contact timing before and after key reduction.
4. Reimport into the actual controller. Test interruption, blending, variable render rates and repeated playback. Check attachment alignment, bounds and culling at the widest pose. Profile distant actors under [animation budgets](../optimization/animation.md).

A turntable is review evidence only. Exclude its camera, rotating parent and demonstration actions from the game export.

Optional reference: [animation](https://github.com/RobLe3/cc-blender-skill/tree/a2634b588e80265e796aa53f8ab178d75105c2af/plugin/skills/blender-animation).
