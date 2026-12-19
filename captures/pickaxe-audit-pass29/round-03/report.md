# Pickaxe audit pass 29 round 3 - PickaxeJuice.hitPoints

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeJuice.hitPoints passed non-number pick or hits to tonumber and let an infinite pick read as tier 2.
- **Fix:** hitPoints rejects non-number inputs and resets non-finite pick to 1 and hits to 0 before the rules.
- **New vs earlier passes:** Pass 19 round 8 floored fractional pick and hits; non-number to tonumber and infinite resets were not covered.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 29 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass29_round03.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 29 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `87acc787` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
