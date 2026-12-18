# NPC audit pass 29 round 20 - DeepWell.buildGirl guards the girl model Name write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.buildGirl wrote the Girl model Name raw after People.build, so a failed Name write could error the girl build before its attributes.
- **Fix:** DeepWell.buildGirl wraps the girl model Name write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass29_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round20.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
