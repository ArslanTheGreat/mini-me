# NPC audit pass 22 round 16 - NpcTalk.lastLineFor guards the HG_LastLine lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.lastLineFor called model:FindFirstChild for HG_LastLine raw, so a failed lookup could error startup and prompt presses.
- **Fix:** NpcTalk.lastLineFor wraps model:FindFirstChild("HG_LastLine") inside pcall and uses nil on failure.
- **Proof method:** `scripts/test/test_npc_pass22_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round16.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
