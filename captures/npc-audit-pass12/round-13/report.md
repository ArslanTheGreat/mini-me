# NPC audit pass 12 round 13 - TalkBox.bindRemote guards the event IsA check

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** bindRemote called event:IsA directly, so a non-Instance event errored the bind instead of being ignored.
- **Fix:** call event:IsA inside pcall and connect the OnClientEvent listener only when ok and the event is a RemoteEvent.
- **Proof method:** `scripts/test/test_npc_pass12_round13.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `b3ef3647`
- **Test:** `scripts/test/test_npc_pass12_round13.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
