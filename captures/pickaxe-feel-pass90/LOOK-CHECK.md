# Pickaxe Feel Pass 90 swing stage and seam stage check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Click each of swing one, two and three beside seams at Stage 0, 1 and 2 (all nine pairs): the arc goes down, left, right by swing number, the seam look reads its own Stage 0-2, and the hit number shows the swing number.
2. Put away and re-equip the pickaxe, swap tier, respawn and cancel a swing: carry returns to the shoulder rest cleanly; seam Stage looks stay on the seam and never stick to the character.
3. Watch the Output for `[Carry] feel pass 90 ready:` and `[Juice] feel pass 90 ready:`; no red errors.
4. Reset or break a seam while a cue is showing: the old cue and listener drop; the next hit on that seam starts clean.
5. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15; phone touch swing and rest still read correctly on a small screen.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `5bca6000c`.
