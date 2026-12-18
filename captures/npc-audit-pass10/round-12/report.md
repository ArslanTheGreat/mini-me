# NPC audit pass 10 round 12 - TalkBox rebinds a replaced HG_Talk remote

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox connected once to the first HG_Talk remote, so a replaced remote never delivered lines.
- **Fix:** track boundRemote, add bindRemote and check for a live HG_Talk remote in watch.
- **Proof method:** `scripts/test/test_npc_pass10_round12.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `84511e20`
- **Test:** `scripts/test/test_npc_pass10_round12.py`
- **Before fix:** exit 1 (source assertions failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
