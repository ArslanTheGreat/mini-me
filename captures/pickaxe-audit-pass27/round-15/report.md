# Pickaxe audit pass 27 round 15 - MineLifeClient.startStrike refuses a non-number Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Pass note:** pass 25 closed on `origin/main` while this cycle ran. Pass 27 is a fresh cycle after pass 25 and does not overwrite pass 25.
- **Fault found:** MineLifeClient.startStrike let a non-number Health body pass the dead check and start the swing.
- **Fix:** startStrike resets the pattern, stops the loop, publishes idle and returns for a non-number Health body.
- **New vs earlier passes:** Pass 23 round 20 guarded infinite startStrike Health and pass 22 rounds 17-18 guarded swing and contact Health; non-number startStrike Health was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass27_round15.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass27_round15.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `db7a169f`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
