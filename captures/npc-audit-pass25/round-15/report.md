# NPC audit pass 25 round 15 - TownFolk.start guards the TownFolk folder lookup on restart inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called workspace FindFirstChild for the old TownFolk folder raw on restart, so a failed lookup could error the town rebuild.
- **Fix:** TownFolk.start wraps the old TownFolk folder lookup on restart inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round15.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
