# Pickaxe Feel Pass 98 tier swap check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hold stone pickaxe and swap up to gold or crystal: one swing on the swap frame uses the new tier glow, hit beat, break sound and arc; no stone arc carries over.
2. Swap back down from a high tier to stone or wood: the first swing uses the lower tier arc and sound, with no high-tier arc or delayed sound left.
3. Start a swing on the exact swap frame: the new tier owns the arc, hit beat and break sound; no old-tier arc appears beside it.
4. Make two quick swings across a swap: each swing gets its own arc and sound in the tier held for that swing; no old arc and no duplicate late arc.
5. Watch output: `[Carry] feel pass 98 ready:` and `[Juice] feel pass 98 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Part A report
The origin 3cf6e494d parity table (37 BETA/map mismatch files), 17 origin-introduced commits and changed constants before/after is in `docs/PICKAXE-FEEL-PASS98.md`, Part A. Reported only; no origin file edited.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `ccf43efdb`.
