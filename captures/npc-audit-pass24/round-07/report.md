# NPC audit pass 24 round 07 - NpcTalk trigger guards the HG_TalkCount write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk trigger wrote the HG_TalkCount attribute raw before FireClient, so a failed count write could stop the talk lines.
- **Fix:** NpcTalk trigger wraps the HG_TalkCount write inside pcall so FireClient still runs.
- **Proof method:** `scripts/test/test_npc_pass24_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round07.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
