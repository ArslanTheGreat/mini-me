# Pickaxe audit pass 9 round 15 - The prompt tier gate sanitizes Pick and the player's pick level

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** MiningService.onPrompt normalized the model Pick requirement but still compared raw profile.pick, so NaN profile.pick skipped the gate and a string or fractional pick misread it; profile.pick is now converted, defaulted and floored before the comparison.
- **Fix:** applied in the source and proved by the focused test below.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass9_round15.py` (1 test method(s))
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass9_round15` plus focused older tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
- **Pass 337 compatibility follow-up:** the earlier gate line pinned by `test_pickaxe_pass337.py` is kept as `if (profile.pick or 1) < need then`. The sanitized pick is placed in a local profile view for that comparison; the real saved profile is not mutated. Both the pass 9 round 15 test and pass 337 tests pass.

