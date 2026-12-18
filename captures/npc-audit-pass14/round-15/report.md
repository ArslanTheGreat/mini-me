# NPC audit pass 14 round 15 - Guidance.restore clamps a negative saved lastDust to 0

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.restore accepted a negative saved lastDust through finiteNumber, so dust tracking started below zero.
- **Fix:** Clamp the restored lastDust with math.max(0, finiteNumber(saved.lastDust, s.lastDust)).
- **Proof method:** `scripts/test/test_npc_pass14_round15.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round15.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
