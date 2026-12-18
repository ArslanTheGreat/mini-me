# NPC audit pass 34 round 17 - DeepWell.buildPortal guards the sign posts, board, sign text and sign light build inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.buildPortal built and attached the sign posts, board, sign text and sign light raw, so a failed sign build could error the whole portal.
- **Fix:** DeepWell.buildPortal wraps the sign posts, board, sign text and sign light build inside pcall.
- **Proof method:** `scripts/test/test_npc_pass34_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round17.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
