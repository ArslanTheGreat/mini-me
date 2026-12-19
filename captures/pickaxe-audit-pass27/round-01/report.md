# Pickaxe audit pass 27 round 1 - PickaxeCarry.returnBlendFor refuses a non-table RETURN_BLEND_STAGE

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Pass note:** pass 25 closed on `origin/main` while this cycle ran. Pass 27 is a fresh cycle after pass 25 and does not overwrite pass 25.
- **Fault found:** PickaxeCarry.returnBlendFor indexed a non-table RETURN_BLEND_STAGE and errored before its fallback.
- **Fix:** returnBlendFor resets a non-table RETURN_BLEND_STAGE to an empty table before the stage lookup.
- **New vs earlier passes:** Pass 24 round 18 guarded non-table RHYTHM_RETURN and pass 25 rounds 8-10 guarded RETURN_HOLD_STAGE, SWING_DROP and RELEASE_URGENCY; RETURN_BLEND_STAGE was still unguarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass27_round01.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass27_round01.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `db7a169f`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
