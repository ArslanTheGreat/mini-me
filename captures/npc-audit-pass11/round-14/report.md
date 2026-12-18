# NPC audit pass 11 round 14 - TalkBox.bindRemote disconnects the old remote listener

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.bindRemote replaced boundRemote and connected the new HG_Talk remote without disconnecting the old OnClientEvent connection, so lines from the old remote could still open the box.
- **Fix:** store the connection in boundConnection, disconnect a previous connection inside pcall, and save the new connection.
- **Proof method:** `scripts/test/test_npc_pass11_round14.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `850c5bf3`
- **Test:** `scripts/test/test_npc_pass11_round14.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
