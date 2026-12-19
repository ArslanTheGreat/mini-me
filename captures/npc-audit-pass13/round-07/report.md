# NPC audit pass 13 round 07 - TalkBox.bindRemote stores the live remote only after a valid IsA check

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.bindRemote set remote = event before the IsA check, so a non-RemoteEvent event became the live remote and hide() could error reading FireServer.
- **Fix:** Set remote = event inside the okRemote and isRemote branch.
- **Proof method:** `scripts/test/test_npc_pass13_round07.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round07.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
