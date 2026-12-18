# NPC audit pass 27 round 08 - NpcTalk.start guards the model child list scan inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called model GetChildren raw while collecting prompt children, so a failed child scan could error the person scan.
- **Fix:** NpcTalk.start wraps the model child list scan inside pcall.
- **Proof method:** `scripts/test/test_npc_pass27_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass27_round08.py` (fix commit `9df0e76be`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
