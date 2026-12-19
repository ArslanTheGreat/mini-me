# NPC audit pass 23 round 10 - NpcTalk second-press close guards said clear and attribute writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk second-press close wrote said Value and the talk hold and closed attributes raw, so one failed write could error the prompt handler.
- **Fix:** NpcTalk second-press close wraps the said Value clear, HG_TalkHold clear, FireClient, HG_TalkClosed count and workspace HG_TalkClosed write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round10.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
