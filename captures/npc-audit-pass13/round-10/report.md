# NPC audit pass 13 round 10 - Guidance.restore requires whole awarded indices

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.restore accepted a fractional awarded index as a whole step because it lacked the i == math.floor(i) check.
- **Fix:** Require a finite whole index from 1 to #STEPS in restore's awarded loop.
- **Proof method:** `scripts/test/test_npc_pass13_round10.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round10.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
