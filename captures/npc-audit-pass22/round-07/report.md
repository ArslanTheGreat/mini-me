# NPC audit pass 22 round 07 - TalkBox.watch guards the live HG_Talk lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.watch called ReplicatedStorage:FindFirstChild for HG_Talk raw, so a failed lookup could error the heartbeat.
- **Fix:** TalkBox.watch wraps the live HG_Talk FindFirstChild lookup inside pcall and uses nil on failure.
- **Proof method:** `scripts/test/test_npc_pass22_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round07.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
