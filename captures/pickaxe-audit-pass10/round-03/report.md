# Pickaxe audit pass 10 round 3 - PickaxeJuice.profile rejects NaN and infinite pick ids

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** PickaxeJuice.profile passed a NaN or infinite pick id into math.clamp after floor, so a bad pick id could resolve through NaN arithmetic instead of falling back to the first profile.
- **Fix:** profile now converts pick to n and falls back to 1 when n is missing, NaN, below 1 or infinite, before clamping to the ladder.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass10_round03.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass10_round03` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
