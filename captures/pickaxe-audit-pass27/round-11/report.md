# Pickaxe audit pass 27 round 11 - MineLifeClient.pickTier rejects a non-finite equipped record pick

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Pass note:** pass 25 closed on `origin/main` while this cycle ran. Pass 27 is a fresh cycle after pass 25 and does not overwrite pass 25.
- **Fault found:** MineLifeClient.pickTier floored an equipped tier record pick with a NaN or infinite value.
- **Fix:** pickTier requires a finite record pick before the clamp and otherwise falls back to BETA_Pick.
- **New vs earlier passes:** Pass 21 round 15 guarded non-finite BETA_Pick and pass 4 round 20 checked equipped record.pick type; finite record.pick was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass27_round11.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass27_round11.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `db7a169f`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
