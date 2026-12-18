# NPC audit pass 28 round 18 - DeepWell.buildPortal guards the rim Highlight creation, config and attachment inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.buildPortal created, configured and attached the rim Highlight raw, so a failed rim build could error the whole portal.
- **Fix:** DeepWell.buildPortal wraps the rim Highlight creation, config and attachment inside pcall.
- **Proof method:** `scripts/test/test_npc_pass28_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round18.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
