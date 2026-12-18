# NPC audit pass 22 round 13 - NpcTalk.start guards both workspace descendant scans inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called workspace:GetDescendants raw in both the person and orphan scans, so a failed scan could error startup.
- **Fix:** NpcTalk.start wraps both workspace:GetDescendants scans inside pcall and uses empty lists on failure.
- **Proof method:** `scripts/test/test_npc_pass22_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round13.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
