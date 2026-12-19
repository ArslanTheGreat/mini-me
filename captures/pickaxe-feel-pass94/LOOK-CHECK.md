# Pickaxe Feel Pass 94 ride attribute check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Mount skates while holding the pickaxe: carry suspends at once; dismount returns the arm and grip to the shoulder rest cleanly.
2. Mount the bike and reli-bike: carry suspends at once while HipHeight rises; dismount returns cleanly with no snap.
3. Mount any ride mid-swing: the swing look cancels at once; no arc, bar, number or sound sticks; next click starts at swing one.
4. Switch straight between ride types or between HG_Ride and HG_Riding: carry does not flicker back on between them.
5. Respawn while HG_Ride is still set: carry stays suspended until Ride.drop clears it, then returns cleanly.
6. Hoverboard still suspends through HG_Riding true and returns cleanly on dismount.
7. Output shows `[Carry] feel pass 94 ready:` and `[Juice] feel pass 94 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `98a3c1170`.
