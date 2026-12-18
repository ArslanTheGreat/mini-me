# NPC audit pass 25 round 16 - TownFolk.start guards the safeLook X and Z field reads inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start read safeLook.X and safeLook.Z raw, so a throwing look target field could error that person's placement.
- **Fix:** TownFolk.start wraps the safeLook X and Z field reads inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round16.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
