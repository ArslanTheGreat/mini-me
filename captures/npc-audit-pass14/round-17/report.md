# NPC audit pass 14 round 17 - Guidance.tick rejects a non-Instance player Character

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.tick called ch:FindFirstChild on any truthy player.Character, so a malformed character value errored the tick.
- **Fix:** Clear ch when it is not nil and typeof(ch) ~= "Instance" before searching for the root.
- **Proof method:** `scripts/test/test_npc_pass14_round17.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round17.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
