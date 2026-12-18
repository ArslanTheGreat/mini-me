# NPC audit pass 13 round 09 - Guidance.snapshot keeps only whole awarded step keys

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.snapshot copied any key from s.awarded into the saved profile, including string, fractional or out-of-range keys.
- **Fix:** Keep only a whole step index from 1 to #STEPS in the saved awarded table.
- **Proof method:** `scripts/test/test_npc_pass13_round09.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round09.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
