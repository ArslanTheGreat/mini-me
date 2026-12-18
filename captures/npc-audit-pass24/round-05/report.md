# NPC audit pass 24 round 05 - NpcTalk switch-to-new-NPC cleanup guards old line and old hold clears inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk switch-to-new-NPC cleanup cleared the old speaker line and hold raw, so a failed clear could error the new talk.
- **Fix:** NpcTalk switch-to-new-NPC cleanup wraps the old line clear and old hold clear inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round05.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
