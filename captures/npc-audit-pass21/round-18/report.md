# NPC audit pass 21 round 18 - DeepWell.pulse guards ring colour reads, writes and delayed restore

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse let a malformed ring colour read, write or delayed restore error the portal pulse.
- **Fix:** DeepWell.pulse wraps ring colour read, write and delayed restore inside pcall.
- **Proof method:** `scripts/test/test_npc_pass21_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round18.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
