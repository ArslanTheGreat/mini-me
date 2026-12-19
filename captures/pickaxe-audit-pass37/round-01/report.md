# Pickaxe audit pass 37 round 1 - OreNodes.validCount raw count guard

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** OreNodes.validCount raw count guard fault on the pickaxe/mining/tool path.
- **Fix:** validCount refuses a non-number, non-string count before tonumber.
- **New vs earlier passes:** OreNodes had no audit round in passes 1 to 35; validCount passed a table or boolean count straight to tonumber.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 37 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass37_round01.py`
- **Before fix:** exit 1 (20 of 20 pre-fix failures)
- **After fix:** exit 0 (pass); focused pass 37 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `c404125f` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
