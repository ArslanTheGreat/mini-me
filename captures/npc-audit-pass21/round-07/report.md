# NPC audit pass 21 round 07 - People ignores a legacy boolean HG_TalkHold instead of freezing the walker

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People heartbeat treated boolean HG_TalkHold true as an eternal pause so the walker stood still forever.
- **Fix:** People heartbeat ignores boolean HG_TalkHold true so a legacy boolean cannot freeze a walker forever.
- **Proof method:** `scripts/test/test_npc_pass21_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round07.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
