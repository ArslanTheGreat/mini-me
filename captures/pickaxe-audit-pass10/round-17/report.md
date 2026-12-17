# Pickaxe audit pass 10 round 17 - MiningService.takeCores caps the loop to the cores present

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** takeCores looped want times even when the core list was empty or shorter, so an infinite count could spin forever.
- **Fix:** takeCores now takes math.min(want, #list) and loops only that many times, keeping the single-core return rule.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass10_round17.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass10_round17` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
