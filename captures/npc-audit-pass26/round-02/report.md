# NPC audit pass 26 round 02 - TalkBox startup guards the CharacterRemoving and Heartbeat connections inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox startup connected the CharacterRemoving and Heartbeat handlers raw, so a failed connect could error startup before the ready print.
- **Fix:** TalkBox startup wraps the CharacterRemoving and Heartbeat watch connections inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round02.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
