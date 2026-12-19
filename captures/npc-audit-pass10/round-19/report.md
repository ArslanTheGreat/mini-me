# NPC audit pass 10 round 19 - DeepWell.addDust guards the Miner bonus count

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.addDust compared p.collection['miner'] > 0 without checking it was a finite number, so corrupt state errored.
- **Fix:** read the Miner count into a local and add the bonus only for a finite positive number.
- **Proof method:** `scripts/test/test_npc_pass10_round19.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `92b7ad88`
- **Test:** `scripts/test/test_npc_pass10_round19.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
