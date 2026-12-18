# NPC audit pass 21 round 02 - NpcTalk rejects a blank PersonName outside TownFolk

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.isPerson accepted a whitespace-only PersonName outside TownFolk and put a Talk prompt on it.
- **Fix:** NpcTalk.isPerson rejects a whitespace-only PersonName outside TownFolk while keeping empty-string fallback names.
- **Proof method:** `scripts/test/test_npc_pass21_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round02.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
