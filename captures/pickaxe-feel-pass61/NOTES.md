# Pass 61 proof frames - what to look for in each frame (TEST ONLY)

These are source-based SVG mockups for each pass 61 change, not live Studio Play screenshots.
Live Play look is still owed on TahaLaptop. The spec check is in `LOOK-CHECK.md` and `look-check.svg`.

- `frames/r01-idle-tilt.svg` - Look for the pick head tilting slowly on the shoulder (0.006 rad at 0.33 Hz) while the hand stays on the grip and the shaft stays on the shoulder.
- `frames/r02-walk-bend.svg` - Look for a slight bend of the shaft with each step (0.007 rad) while the head stays planted on the shoulder.
- `frames/r03-run-nod.svg` - Look for the head dipping a little on each foot contact while running (0.007 rad), with the flight lift kept.
- `frames/r04-air-back.svg` - Look for the shaft sitting slightly further back in the air (0.010 rad) while the head still clears the shoulder.
- `frames/r05-land-side.svg` - Look for a small side settle of the head on landing (0.008 rad) that returns to the rest pose.
- `frames/r06-slash-core-white.svg` - Look for a cleaner near-white core line in the slash (5% mix) on dark rock; the slash stays light and short.
- `frames/r07-slash-center-lift.svg` - Look for the crescent bowing slightly higher through its middle (0.02 extra lift) while it lingers.
- `frames/r08-slash-tail-glow.svg` - Look for the trailing slash tail staying visible a little longer before fading in the same 1.0 s.
- `frames/r09-weak-spot-grow.svg` - Look for the weak-spot shine growing a little from hit 2 to hit 4 (+5% per later hit, cap +20%) and hiding on the breaking blow.
- `frames/r10-weak-spot-tint.svg` - Look for the weak spot leaning warm gold on an ore node while a seam stays near white-warm (12% hit-colour tint).
- `frames/r11-break-dust-lift-reset.svg` - Look for break dust puffs rising slightly (lift 0.10) before drifting out, and the pooled parts resetting out of sight after 0.42 s.
- `frames/r12-break-shade-drop.svg` - Look for the dark shade sinking slightly (0.06 studs) while it collapses height first (60%) then width (40%) over 0.20 s.
- `look-check.svg` - Look for the spec check (grip frame head at -X, shoulder rest, tier look table) and the flagged weird items.
