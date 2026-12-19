# NPC audit pass 21 round 11 - People.nearWalker guards the other walker Position read

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.nearWalker let a bad other walker root Position read error the heartbeat for every walker.
- **Fix:** People.nearWalker reads the other walker root Position inside pcall and skips that walker if the read fails.
- **Proof method:** `scripts/test/test_npc_pass21_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round11.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
