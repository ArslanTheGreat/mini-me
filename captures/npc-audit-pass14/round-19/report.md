# NPC audit pass 14 round 19 - DeepWell.addDust guards a non-table profile collection

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.addDust read p.collection["miner"] without a table check, so a corrupt collection errored the Miner bonus test.
- **Fix:** Set p.collection to an empty table when it is not a table before reading the Miner count.
- **Proof method:** `scripts/test/test_npc_pass14_round19.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round19.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
