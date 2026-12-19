# NPC audit pass 20 round 02 - Ida gets a three-line dialog exchange

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Ida had one dialog line, so the talk box closed after a single sentence.
- **Fix:** Ida now has three short lines: the early queue, the slow board and a miner's patience.
- **Proof method:** `scripts/test/test_npc_pass20_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round02.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
