# NPC audit pass 26 round 09 - People.build guards the HumanoidRootPart lookup inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called model FindFirstChild for HumanoidRootPart raw, so a failed root lookup could error the whole person build.
- **Fix:** People.build wraps the HumanoidRootPart lookup inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round09.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
