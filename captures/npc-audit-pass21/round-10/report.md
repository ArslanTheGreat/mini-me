# NPC audit pass 21 round 10 - NpcTalk guards destroying a malformed wrong-class old remote

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start let a wrong-class HG_Talk remote whose Destroy throws stop the fresh remote and all prompts.
- **Fix:** NpcTalk.start wraps old wrong-class remote Destroy inside pcall and still creates a fresh RemoteEvent.
- **Proof method:** `scripts/test/test_npc_pass21_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round10.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
