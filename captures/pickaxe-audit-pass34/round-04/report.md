# Pickaxe audit pass 34 round 4 - PickaxeJuiceClient.flash refuses non-number flashSeconds

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeJuiceClient.flash passed a table or boolean CONFIG.flashSeconds to tonumber.
- **Fix:** flash reads rawFlashSeconds from CONFIG and clears a non-number, non-string value before the existing tonumber so 0.18 applies.
- **New vs earlier passes:** Pass 19 round 11 guarded non-finite flashSeconds after tonumber; the raw type was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 34 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass34_round04.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 34 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `0fee5528` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
