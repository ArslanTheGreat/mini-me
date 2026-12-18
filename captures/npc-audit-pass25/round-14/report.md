# NPC audit pass 25 round 14 - TownFolk.clearAt guards the TownFolk folder lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.clearAt called workspace FindFirstChild for TownFolk raw, so a failed folder lookup could error the clearance check.
- **Fix:** TownFolk.clearAt wraps the TownFolk folder lookup inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round14.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
