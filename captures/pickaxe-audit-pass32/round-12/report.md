# Pickaxe audit pass 32 round 12 - PickaxeJuice.isRare rareGrade type

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeJuice.isRare passed a table or boolean CONFIG.rareGrade to tonumber, which errored.
- **Fix:** isRare clears a non-number, non-string CONFIG.rareGrade to nil before tonumber so the rare = 4 fallback applies.
- **New vs earlier passes:** Pass 29 round 2 guarded the grade input and rare fallback; the raw CONFIG.rareGrade type was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 32 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass32_round12.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 32 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `4cd5d37d` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
