# NPC audit pass 22 round 14 - NpcTalk.start guards the HG_TalkDressed attribute write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start wrote model HG_TalkDressed raw, so a failed attribute write skipped the person prompt and errored startup.
- **Fix:** NpcTalk.start wraps model:SetAttribute("HG_TalkDressed", true) inside pcall.
- **Proof method:** `scripts/test/test_npc_pass22_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round14.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
