# NPC audit pass 20 round 16 - Deep Well buildGirl only passes string extra lines

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** buildGirl would pass any non-string line2 or line3 value into the dialog list and could break the talk lines.
- **Fix:** buildGirl builds girlLines from girl.line and inserts line2 and line3 only when type(...) == 'string'.
- **Proof method:** `scripts/test/test_npc_pass20_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round16.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
