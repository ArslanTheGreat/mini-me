# NPC audit pass 14 round 06 - TownFolk.clearAt guards part:IsA inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.clearAt called part:IsA on any overlap entry, so a non-Instance entry errored the clearance check.
- **Fix:** Call part:IsA inside pcall and skip an entry that fails or is not a BasePart.
- **Proof method:** `scripts/test/test_npc_pass14_round06.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round06.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
