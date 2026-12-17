# Pickaxe audit pass 10 round 11 - PickaxeJuiceClient late pooled timers skip destroyed parts

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** Late flash, chip and hit-number timers wrote to pooled parts after the pool folder was destroyed, with no Parent guard.
- **Fix:** Each late timer now checks that its pooled part still exists and has a Parent before writing, and the number timer also checks the billboard.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass10_round11.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass10_round11` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
