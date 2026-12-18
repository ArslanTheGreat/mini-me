# NPC audit pass 13 round 02 - People.place checks foot size and feet position are finite

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.place read foot.Size.Y without a finite check, so a corrupt foot size made the floor offset NaN and PivotTo NaN.
- **Fix:** Read foot.Size.Y into sizeY and require finite sizeY and foot.Position.Y before computing feetY.
- **Proof method:** `scripts/test/test_npc_pass13_round02.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round02.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
