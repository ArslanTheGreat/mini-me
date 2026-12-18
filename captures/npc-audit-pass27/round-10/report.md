# NPC audit pass 27 round 10 - NpcTalk.start guards the reattached nested prompt Parent check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start read d.Parent raw after reattaching a nested prompt, so a failed Parent check could error nested prompt reuse.
- **Fix:** NpcTalk.start wraps the reattached nested prompt Parent check inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round10.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
