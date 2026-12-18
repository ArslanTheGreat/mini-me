# NPC audit pass 21 round 20 - DeepWell.buildGirl stores sanitized string girl attributes

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.buildGirl copied non-string name, line or role values straight into SetAttribute.
- **Fix:** DeepWell.buildGirl sanitizes GirlName, GirlLine and GirlRole to strings before SetAttribute.
- **Proof method:** `scripts/test/test_npc_pass21_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round20.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
