# Pickaxe audit pass 23 round 8 - PickaxeClient.tierNow rejects an infinite BETA_Pick

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeClient.tierNow accepted an infinite BETA_Pick through t >= 1 and displayed the top tier. Fix: tierNow returns 0 for an infinite BETA_Pick before the clamp.
- **New vs earlier passes:** Pass 7 round 13 and pass 9 round 11 guarded NaN and fractional tierNow; +inf passing t >= 1 was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass23_round08.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass23_round08` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `29ff4e7f` - test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
