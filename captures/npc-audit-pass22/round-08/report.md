# NPC audit pass 22 round 08 - People.place guards the floor raycast and hit Position read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.place called workspace:Raycast and read hit.Position raw, so a failed floor cast could error placement.
- **Fix:** People.place wraps workspace:Raycast and the hit Position check inside pcall and keeps the base floor on failure.
- **Proof method:** `scripts/test/test_npc_pass22_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass22_round08.py` (fix commit `58557454a`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
