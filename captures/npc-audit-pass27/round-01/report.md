# NPC audit pass 27 round 01 - TalkBox startup guards the Escape InputBegan connection inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox startup connected the Escape InputBegan handler raw, so a failed input connect could error startup before the ready print.
- **Fix:** TalkBox startup wraps the Escape InputBegan connection inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round01.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
