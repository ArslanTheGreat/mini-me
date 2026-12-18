# NPC audit pass 14 round 20 - Guidance.snapshot replaces a corrupt non-table daily slot

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.snapshot indexed slot.win on every ipairs slot, so a non-table daily slot errored the save snapshot.
- **Fix:** Write a blank daily slot when the source slot is not a table and keep the full copy on a table.
- **Proof method:** `scripts/test/test_npc_pass14_round20.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round20.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
