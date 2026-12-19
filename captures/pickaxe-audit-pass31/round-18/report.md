# Pickaxe audit pass 31 round 18 - ToolOwn.wantedIds

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** ToolOwn.wantedIds passed a table or boolean BETA_Pick attribute to tonumber, which errored.
- **Fix:** wantedIds reads rawPick and clears it to nil when it is not a number or string before tonumber.
- **New vs earlier passes:** Pass 17 round 6 (superseded) guarded an infinite pick and pass 28 round 20 guarded a non-Instance player; the raw BETA_Pick type was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 31 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass31_round18.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 31 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `5b01f15c` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
