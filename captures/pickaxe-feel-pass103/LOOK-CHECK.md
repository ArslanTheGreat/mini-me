# Pickaxe Feel Pass 103 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Drag mouse and touch just past 18 px: both start dragging at the same distance; at exactly 18 px neither drags. A drag starting at the edge behaves the same on mouse and touch.
2. Lose window focus mid-drag or mid-swing: when focus comes back, Carry is restored with no stuck drag memory and Juice has no sound, arc, hit number or flash left running.
3. Put two fingers on the screen during a swing and lift one: no second swing, no dropped swing; drag lock stays until the last finger lifts.
4. Check all eight tiers (wood, stone, copper, iron, gold, crystal, obsidian, uranium) in hand and stowed. Stowed uses measured 3.3-stud grip X. In hand the five owned meshes are Y-long while protected Pickaxe uses size.X, so the protected geometry question is reported for all eight tiers.
5. Check output: `[Carry] feel pass 103 ready:` and `[Juice] feel pass 103 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `973a58492`.
