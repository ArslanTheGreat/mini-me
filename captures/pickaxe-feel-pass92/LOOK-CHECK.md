# Pickaxe Feel Pass 92 sound check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hit one seam three times fast: each click gives one clean hit tick; no cut-off click, no double tick, no new sound pile.
2. Hit four times fast, then six hits across two seams: the pool wraps cleanly and the last voice restarts from the start.
3. Break a seam: one break knock under the hit click; ore hit sounds lower in pitch; bare hand and air miss are silent.
4. Pitch rises with seam stage and stays in a valid range; recycled slots do not keep the last seam pitch.
5. Put away, tier swap, respawn, teleport, rejoin, hide or destroy the GUI: sounds stop and nothing plays after respawn.
6. Output shows `[Juice] feel pass 92 ready:` with sound pool size 3, built count, root state and cleanup list; no red errors.
7. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `6d05e5962`.
