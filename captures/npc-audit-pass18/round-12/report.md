# NPC audit pass 18 round 12 - TownFolk.clearAt rejects a non-table overlap result

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.clearAt iterated the workspace:GetPartBoundsInBox result raw, so a non-table result errored the clear check.
- **Fix:** Fail closed with false unless the overlap result is a table before iterating it.
- **Proof method:** `scripts/test/test_npc_pass18_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round12.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
