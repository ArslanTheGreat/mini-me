# NPC audit pass 24 round 20 - DeepWell.spawnGirls guards attaching a built girl and setting Home inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.spawnGirls assigned model.Parent and Home raw, so a failed girl attach could error the spawn and leave a half-built girl behind.
- **Fix:** DeepWell.spawnGirls wraps attaching the girl and setting Home inside pcall, destroys the model and continues on failure.
- **Proof method:** `scripts/test/test_npc_pass24_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round20.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
