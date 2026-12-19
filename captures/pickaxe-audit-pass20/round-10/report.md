# Pickaxe audit pass 20 round 10 - PickaxeJuiceClient sanitizes the pool sizes

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeJuiceClient.ensurePool and chips looped on raw CONFIG counts, so a NaN, negative or huge count errored or built a huge pool. Fix: a poolCount helper clamps each count to a finite whole value and ensurePool/chips use it.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass20_round10.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass20_round10` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `d29bc37f` - fix, test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
