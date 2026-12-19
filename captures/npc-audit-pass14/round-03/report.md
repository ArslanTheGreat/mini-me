# NPC audit pass 14 round 03 - People.animateWalk reads root velocity inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.animateWalk read entry.root.AssemblyLinearVelocity raw, so a malformed or non-BasePart root errored the walk gait.
- **Fix:** Check entry.root is a BasePart and read AssemblyLinearVelocity inside pcall before using its magnitude.
- **Proof method:** `scripts/test/test_npc_pass14_round03.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round03.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
