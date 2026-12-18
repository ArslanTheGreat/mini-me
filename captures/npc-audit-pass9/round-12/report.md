# NPC audit pass 9 round 12 - TownFolk.farFromOccupied skips malformed occupied entries

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.farFromOccupied did arithmetic with spot.x and spot.z on every occupied entry, so a malformed table or non-finite coordinate errored or rejected every candidate spot.
- **Fix:** require a table with finite numeric x and z before the spacing check; other entries are skipped.
- **Proof method:** `scripts/test/test_npc_pass9_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `fff80065`
- **Test:** `scripts/test/test_npc_pass9_round12.py`
