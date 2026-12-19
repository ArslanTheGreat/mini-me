# NPC audit pass 23 round 12 - NpcTalk PlayerRemoving handler guards said clear and talk hold clear inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk PlayerRemoving handler cleared said Value and the talk hold attribute raw, so a failed write could error player removal cleanup.
- **Fix:** NpcTalk PlayerRemoving handler wraps the said Value clear and previous person HG_TalkHold clear inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round12.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
