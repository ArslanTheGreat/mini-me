# NPC audit pass 12 round 08 - NpcTalk.start disconnects the old server remote listener

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Replacing the HG_Talk remote left the old remote OnServerEvent connection live, so a stale remote could still take closed actions.
- **Fix:** track remoteConnection, disconnect the old listener inside pcall before wiring the new remote.
- **Proof method:** `scripts/test/test_npc_pass12_round08.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `aabd262c`
- **Test:** `scripts/test/test_npc_pass12_round08.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
