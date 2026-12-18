# NPC audit pass 21 round 17 - DeepWell.cheer rejects non-string ids and guards the attribute write

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.cheer indexed the girl table with a non-string key and let a failed cheer attribute write error the caller.
- **Fix:** DeepWell.cheer returns early on a non-string girl id and wraps the CheerUntil attribute write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass21_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round17.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
