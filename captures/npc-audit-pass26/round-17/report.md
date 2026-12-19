# NPC audit pass 26 round 17 - DeepWell.buildPortal guards the portal prompt and portal model attachments inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.buildPortal assigned prompt.Parent and model.Parent raw, so a failed portal attach could error the build before the pulse loop.
- **Fix:** DeepWell.buildPortal wraps the portal prompt and portal model attachments inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round17.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
