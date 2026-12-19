# NPC audit pass 25 round 17 - DeepWell.push guards the player DW attribute writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.push wrote the DW_Shards, DW_PityA, DW_PityS, DW_Pulls and DW_Collection attributes raw, so a failed attribute write could error the push before onReady.
- **Fix:** DeepWell.push wraps the DW_Shards, DW_PityA, DW_PityS, DW_Pulls and DW_Collection player attribute writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass25_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass25_round17.py` (fix commit `fdc348701`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
