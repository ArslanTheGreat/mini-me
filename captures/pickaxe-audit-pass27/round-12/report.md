# Pickaxe audit pass 27 round 12 - PickaxeJuiceClient.clearLook sanitizes slash shape config

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Pass note:** pass 25 closed on `origin/main` while this cycle ran. Pass 27 is a fresh cycle after pass 25 and does not overwrite pass 25.
- **Fault found:** PickaxeJuiceClient.clearLook reset pooled slash arcs from raw CONFIG slash shape values.
- **Fix:** clearLook sanitizes slashLength, slashThickness and slashDepth with finiteNumber before the arc reset.
- **New vs earlier passes:** Pass 19 round 13 sanitized slash shape locals and pass 21 round 11 pooled arc init; clearLook still reset arcs from raw CONFIG.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass27_round12.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass27_round12.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `db7a169f`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
