# NPC audit pass 13 round 14 - Guidance.payDaily ignores a non-finite beforeDust

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.payDaily compared total with a NaN or infinite beforeDust from DUST_ATTR, so a daily reward could look unpaid and retry forever.
- **Fix:** Sanitize beforeDust through finiteNumber before comparing the daily reward total.
- **Proof method:** `scripts/test/test_npc_pass13_round14.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round14.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
