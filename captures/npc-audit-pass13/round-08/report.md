# NPC audit pass 13 round 08 - People heartbeat skips a non-BasePart player HumanoidRootPart

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People heartbeat read hrp.Position from any child named HumanoidRootPart, so a Folder or other non-BasePart player root errored the loop.
- **Fix:** Check hrp:IsA("BasePart") inside pcall and clear hrp when it is not a BasePart before reading Position.
- **Proof method:** `scripts/test/test_npc_pass13_round08.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `994edb35`
- **Test:** `scripts/test/test_npc_pass13_round08.py`
- **Before fix:** exit 1 (20 of 20 pass 13 tests failed on old source)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
