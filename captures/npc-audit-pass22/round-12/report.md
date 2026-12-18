# NPC audit pass 22 round 12 - People heartbeat guards every walker MoveTo call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People heartbeat called entry.humanoid:MoveTo raw in pause, resume, rest and stuck recovery, so a failed MoveTo could error the heartbeat.
- **Fix:** People heartbeat wraps every walker MoveTo call in pause, resume, rest and stuck recovery inside pcall.
- **Proof method:** `scripts/test/test_npc_pass22_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round12.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
