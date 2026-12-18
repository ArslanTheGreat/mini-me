# NPC audit pass 13 round 18 - Guidance.snapshot keeps only whole awardPartial keys

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.snapshot copied any awardPartial key into the saved profile, including string, fractional or out-of-range keys.
- **Fix:** Keep only a whole awardPartial key from 1 to #STEPS + 1 in the saved table.
- **Proof method:** `scripts/test/test_npc_pass13_round18.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round18.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
