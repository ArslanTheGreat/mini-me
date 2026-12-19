# NPC audit pass 11 round 10 - NpcTalk.linesFor guards a malformed model argument

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.linesFor passed any non-nil model straight to customLinesFor, so a malformed model value errored on GetAttribute instead of falling back to role lines.
- **Fix:** call customLinesFor inside pcall and use its result only when the call succeeded and returned lines.
- **Proof method:** `scripts/test/test_npc_pass11_round10.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `850c5bf3`
- **Test:** `scripts/test/test_npc_pass11_round10.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
