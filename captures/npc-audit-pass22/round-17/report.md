# NPC audit pass 22 round 17 - NpcTalk orphan prompt cleanup guards parent reads, attributes and destroy inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk orphan cleanup read parent, attributes and called item:Destroy raw, so a bad orphan could error startup.
- **Fix:** NpcTalk orphan cleanup wraps the parent read, HG_TalkDressed GetAttribute and SetAttribute and item:Destroy inside pcall.
- **Proof method:** `scripts/test/test_npc_pass22_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round17.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
