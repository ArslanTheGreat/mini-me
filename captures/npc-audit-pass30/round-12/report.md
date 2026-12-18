# NPC audit pass 30 round 12 - People.build guards the humanoid health, display, walk and state writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build wrote all humanoid health, display, walk speed and state flags raw after the rig existed, so one failed write could error the person build.
- **Fix:** People.build wraps the humanoid health, display, walk and state writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass30_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass30_round12.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
