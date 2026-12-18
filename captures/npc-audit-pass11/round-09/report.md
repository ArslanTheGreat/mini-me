# NPC audit pass 11 round 09 - TownFolk.nearestDoorway guards a malformed query position

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.nearestDoorway read pos.X and pos.Z directly, so a number or other non-table query position errored before the finite guard could run.
- **Fix:** read pos.X and pos.Z inside pcall and only use them when the read succeeded.
- **Proof method:** `scripts/test/test_npc_pass11_round09.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `8a73c776`
- **Test:** `scripts/test/test_npc_pass11_round09.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
