# NPC audit pass 11 round 07 - TownFolk.farFromOccupied accepts a non-table occupied list

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.farFromOccupied called ipairs(occupied or {}) without checking the container type, so a non-table occupied argument errored instead of allowing the spot check.
- **Fix:** return true at the top when type(occupied) is not table before iterating entries.
- **Proof method:** `scripts/test/test_npc_pass11_round07.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `8a73c776`
- **Test:** `scripts/test/test_npc_pass11_round07.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
