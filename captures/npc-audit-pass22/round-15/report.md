# NPC audit pass 22 round 15 - NpcTalk.nameFor guards the fallback model Name read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.nameFor read the fallback model.Name raw, so a failing Name read could error the prompt trigger.
- **Fix:** NpcTalk.nameFor wraps the fallback model.Name read inside pcall and uses nil on failure.
- **Proof method:** `scripts/test/test_npc_pass22_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round15.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
