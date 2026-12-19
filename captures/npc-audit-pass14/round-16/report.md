# NPC audit pass 14 round 16 - Guidance.sweepCheck reads entry.model only on a table entry

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.sweepCheck indexed entry.model on any entry returned by Seams.all, so a non-table entry errored the sweep.
- **Fix:** Use the entry itself unless type(entry) == "table", and read entry.model only on a table.
- **Proof method:** `scripts/test/test_npc_pass14_round16.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round16.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
