# NPC audit pass 10 round 09 - TownFolk filters handle a missing TownFolk folder

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** floorAt and clearAt built FilterDescendantsInstances as a table holding a nil folder when the TownFolk folder did not exist.
- **Fix:** read the folder once and use an empty filter list when it is absent.
- **Proof method:** `scripts/test/test_npc_pass10_round09.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `1ed745e1`
- **Test:** `scripts/test/test_npc_pass10_round09.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
