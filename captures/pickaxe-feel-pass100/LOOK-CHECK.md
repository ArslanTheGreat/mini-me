# Pickaxe Feel Pass 100 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Tier swap on the third swing beat (right): the swing aborts or finishes clean with no stuck lean, no leftover arc and no head in a stale spot.
2. Drop the pickaxe and pick it up again inside the same swing: one tool in hand, one carry state, no ghost swing.
3. Swap to a higher tier and back within one second, twice in a row: the pick head follows the held tier every time with no lag and no snap to the old spot.
4. Tier swap and rejoin: next swing starts down again. Source check shows the protected `MineLifeClient` pattern has no `HG_PickSwingReset` listener; owner check in Studio is needed and a fix is outside the lane.
5. Check output: `[Carry] feel pass 100 ready:` and `[Juice] feel pass 100 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `d01c23a00`.
