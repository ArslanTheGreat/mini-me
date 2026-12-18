# NPC audit pass 33 round 19 - DeepWell.buildPortal guards portal prompt creation, naming and config inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.buildPortal created, named and configured the portal ProximityPrompt raw, so a failed prompt build could error the portal before its parent attach.
- **Fix:** DeepWell.buildPortal wraps portal prompt creation, naming and config inside pcall.
- **Proof method:** `scripts/test/test_npc_pass33_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round19.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
