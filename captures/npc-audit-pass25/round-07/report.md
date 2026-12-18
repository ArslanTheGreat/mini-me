# NPC audit pass 25 round 07 - NpcTalk.start guards creating, naming and attaching the new prompt inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start created, named and attached a new ProximityPrompt raw, so a failed prompt construction could error the person scan and leave a half-built prompt.
- **Fix:** NpcTalk.start wraps creating, naming and attaching a new ProximityPrompt inside pcall and destroys a half-built prompt on failure.
- **Proof method:** `scripts/test/test_npc_pass25_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round07.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
