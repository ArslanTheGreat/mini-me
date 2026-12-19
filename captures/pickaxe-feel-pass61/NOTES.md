# Pass 61 proof frames - what to look for in each frame folder (TEST ONLY)

Each frame folder holds `frame.svg` (source-based SVG mockup, not a live Studio Play screenshot) and `note.md` (what to look for, whether it looks like it should, and what would be off). Live Play look is still owed on TahaLaptop. The spec check is in `LOOK-CHECK.md` and `look-check.svg`.

- `frames/r01-idle-tilt/` - Look for the pick head tilting slowly on the shoulder (0.006 rad at 0.33 Hz) while the hand stays on the grip and the shaft stays on the shoulder. Looks right in mockup.
- `frames/r02-walk-bend/` - Look for a slight bend of the shaft with each step (0.007 rad) while the head stays planted on the shoulder. Looks right in mockup.
- `frames/r03-run-nod/` - Look for the head dipping a little on each foot contact while running (0.007 rad), with the flight lift kept. Looks right in mockup.
- `frames/r04-air-back/` - Look for the shaft sitting slightly further back in the air (0.010 rad) while the head still clears the shoulder. Looks right in mockup.
- `frames/r05-land-side/` - Look for a small side settle of the head on landing (0.008 rad) that returns to the rest pose. Looks right in mockup.
- `frames/r06-slash-core-white/` - Look for a cleaner near-white core line in the slash (5% mix) on dark rock; the slash stays light and short. Looks right in mockup.
- `frames/r07-slash-center-lift/` - Look for the crescent bowing slightly higher through its middle (0.02 extra lift) while it lingers. Looks right in mockup.
- `frames/r08-slash-tail-glow/` - Look for the trailing slash tail staying visible a little longer before fading in the same 1.0 s. Looks right in mockup.
- `frames/r09-weak-spot-grow/` - Look for the weak-spot shine growing a little from hit 2 to hit 4 (+5% per later hit, cap +20%) and hiding on the breaking blow. Looks right in mockup.
- `frames/r10-weak-spot-tint/` - Look for the weak spot leaning warm gold on an ore node while a seam stays near white-warm (12% hit-colour tint). Looks right in mockup.
- `frames/r11-break-dust-lift-reset/` - Look for break dust puffs rising slightly (lift 0.10) before drifting out, and the pooled parts resetting out of sight after 0.42 s. Looks right and fixes the pass 60 weird item.
- `frames/r12-break-shade-drop/` - Look for the dark shade sinking slightly (0.06 studs) while it collapses height first (60%) then width (40%) over 0.20 s. Looks right in mockup.
- `look-check.svg` + `LOOK-CHECK.md` - Look for the spec check (grip frame head at -X, shoulder rest, tier look table) and the flagged weird items (shared tier silhouette, flat Slate on obsidian/uranium, thin CC0 edge, fixed R11 items, breaking-blow dust slot reuse).
