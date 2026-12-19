# Pickaxe Feel Pass 93 suspended carry check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Sit in a seat while holding the pickaxe: arm and grip return to rest, the pickaxe does not stick in the seat, and there is no stray grip.
2. Ride the owner's hoverboard: the carry suspends while riding and returns cleanly on dismount.
3. Sit down mid-swing: the swing look cancels at once; no arc, bar, number or sound sticks; the next click starts at swing one.
4. Dismount or stand up: the carry blends back over the shoulder without a snap, head stays clear, no inverted pose.
5. Cause a low frame rate or long gap: the head does not jump or invert and the blend completes cleanly.
6. If a climb or swim state is reached: carry stays off while climbing/swimming and returns cleanly after.
7. Output shows `[Carry] feel pass 93 ready:` and `[Juice] feel pass 93 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `3c6985a83`.
