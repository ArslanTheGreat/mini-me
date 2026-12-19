# Pickaxe Feel Pass 95 mid-swing check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Click to swing, then open a card reveal mid-swing: the held swing look clears at once; close the card and the next click starts at swing one with one clean arc.
2. Click to swing, then open the talk prompt mid-swing: same clean cancel; close it and the next click starts at swing one with no stuck number, bar or sound.
3. Swap pickaxe tier mid-swing or unequip the pickaxe mid-swing: no stuck arc, bar, number or sound; next equip starts at straight down.
4. Click while seated or riding: no swing arc, bar, number or sound; carry stays suspended.
5. Click rapidly down, left, right: each hit lands once with one arc; extra clicks during a swing or cooldown are ignored, not queued; bare hand does nothing.
6. Hit a seam so the server Impact lands one frame late: the hit still shows one star, frame and sound, with no second swing arc.
7. Output shows `[Carry] feel pass 95 ready:` and `[Juice] feel pass 95 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `fac130d25`.
