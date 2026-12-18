# NPC audit pass 23 round 16 - People heartbeat guards the stuck teleport CFrame write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People heartbeat wrote entry.root.CFrame raw during stuck teleport recovery, so a failed CFrame write could error the heartbeat.
- **Fix:** People heartbeat wraps the stuck teleport root CFrame write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass23_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass23_round16.py` (fix commit `99e83f365`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
