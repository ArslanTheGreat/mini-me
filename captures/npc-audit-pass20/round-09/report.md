# NPC audit pass 20 round 09 - Ottilie gets a three-line dialog exchange

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Ottilie had one dialog line, so the talk box closed after a single sentence.
- **Fix:** Ottilie now has three short lines: the Deep Well view, warm stones and waiting until dusk.
- **Proof method:** `scripts/test/test_npc_pass20_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round09.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
