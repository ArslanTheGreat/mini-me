# Pickaxe audit pass 31 round 5 - PickaxeJuice.hitStreakSparkUp

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeJuice.hitStreakSparkUp passed a table or boolean streak to tonumber, which errored.
- **Fix:** hitStreakSparkUp resets a non-number, non-string streak to 0 before tonumber.
- **New vs earlier passes:** Pass 29 round 9 guarded hitStreakReach and pass 30 guarded Hot, Bar, Pitch, Afterglow, Warm and Span; SparkUp was still unguarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 31 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass31_round05.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 31 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `81508ab1` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
