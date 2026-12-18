# NPC audit pass 25 round 11 - People.place guards the root HumanoidRootPart lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.place called model FindFirstChild for HumanoidRootPart raw, so a failed root lookup could error placement instead of returning cleanly.
- **Fix:** People.place wraps the HumanoidRootPart lookup inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round11.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
