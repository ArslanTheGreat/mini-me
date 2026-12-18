# NPC audit pass 21 round 15 - TownFolk.clearAt guards the overlap query and fails closed

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.clearAt let a workspace overlap query error stop town placement instead of failing closed.
- **Fix:** TownFolk.clearAt wraps workspace:GetPartBoundsInBox inside pcall and fails closed on a failed query.
- **Proof method:** `scripts/test/test_npc_pass21_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round15.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
