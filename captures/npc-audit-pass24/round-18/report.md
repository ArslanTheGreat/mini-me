# NPC audit pass 24 round 18 - DeepWell.pulse bumpLight guards the Brightness read and write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse bumpLight read and wrote item.Brightness raw, so a failed light read or write could error the portal pulse.
- **Fix:** DeepWell.pulse bumpLight wraps the Brightness read and write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round18.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
