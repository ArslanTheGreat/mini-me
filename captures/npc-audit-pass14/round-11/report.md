# NPC audit pass 14 round 11 - NpcTalk.start sanitizes a corrupt prompt range

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start copied NpcTalk.REACH straight to MaxActivationDistance, so a corrupt range wrote a non-finite prompt distance.
- **Fix:** Reset a non-number, non-finite or non-positive NpcTalk.REACH to 10 before wiring prompts.
- **Proof method:** `scripts/test/test_npc_pass14_round11.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `44d9d566`
- **Test:** `scripts/test/test_npc_pass14_round11.py`
- **Before fix:** exit 1 (20 of 20 pass 14 tests failed or errored on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
