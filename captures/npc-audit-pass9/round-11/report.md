# NPC audit pass 9 round 11 - TownFolk.clearOfDoors skips destroyed and non-finite doors

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.clearOfDoors read d.Position and d.Size on every cached door, so a destroyed door or non-finite position errored or produced a NaN clearance test.
- **Fix:** skip doors without Parent, Position or Size and require finite numeric dx, dz and span before the clearance check.
- **Proof method:** `scripts/test/test_npc_pass9_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `fff80065`
- **Test:** `scripts/test/test_npc_pass9_round11.py`
