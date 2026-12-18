# NPC audit pass 14 round 02 - People.rigOf reads joint.C0 inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.rigOf stored joint.C0 raw on a Motor6D, so a joint whose C0 read failed errored every idle or walk pose.
- **Fix:** Read joint.C0 inside pcall and store the joint only when the base reads cleanly and is not nil.
- **Proof method:** `scripts/test/test_npc_pass14_round02.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round02.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
