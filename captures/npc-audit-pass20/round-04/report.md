# NPC audit pass 20 round 04 - Sedge gets a three-line dialog exchange

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Sedge had two dialog lines and no word on the pull that wakes the Deep Well.
- **Fix:** Sedge now has three short lines, adding the pull that wakes the girls.
- **Proof method:** `scripts/test/test_npc_pass20_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round04.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
