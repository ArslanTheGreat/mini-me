# NPC audit pass 13 round 11 - Guidance.seamSpot reads a model pivot inside pcall and checks it is finite

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.seamSpot read m:GetPivot().Position raw, so a malformed node model errored or sent a non-finite candidate into the distance test.
- **Fix:** Read m:GetPivot().Position inside pcall and accept only finite X, Y and Z before the distance test.
- **Proof method:** `scripts/test/test_npc_pass13_round11.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round11.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
