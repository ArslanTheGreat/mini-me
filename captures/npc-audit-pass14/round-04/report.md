# NPC audit pass 14 round 04 - People heartbeat sanitizes a corrupt pause timer

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The People heartbeat compared and subtracted entry.pause raw, so a non-number pause value errored the heartbeat.
- **Fix:** Reset a non-number, NaN or infinite entry.pause to 0 before the pause logic.
- **Proof method:** `scripts/test/test_npc_pass14_round04.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round04.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
