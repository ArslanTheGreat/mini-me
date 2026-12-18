# NPC audit pass 24 round 08 - NpcTalk.customLinesFor guards the PersonLine attribute read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.customLinesFor read the PersonLine attribute raw, so a failed attribute read could error linesFor instead of falling back to role lines.
- **Fix:** NpcTalk.customLinesFor wraps the PersonLine attribute read inside pcall and falls back to role lines.
- **Proof method:** `scripts/test/test_npc_pass24_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round08.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
