# NPC audit pass 14 round 01 - People.place reads floorCF.LookVector inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.place read floorCF.LookVector raw after only a pcall on Position, so a malformed home CFrame with no LookVector errored placement.
- **Fix:** Read floorCF.LookVector inside pcall and treat a failed read as no look vector before the fallback.
- **Proof method:** `scripts/test/test_npc_pass14_round01.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `3ae240b2`
- **Test:** `scripts/test/test_npc_pass14_round01.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
