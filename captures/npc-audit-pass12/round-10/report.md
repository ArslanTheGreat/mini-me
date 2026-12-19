# NPC audit pass 12 round 10 - NpcTalk.clipLine trims trailing spaces after stripped punctuation

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** clipLine stripped a trailing comma, semicolon or colon but kept the space before it, then appended a period after the space.
- **Fix:** trim trailing whitespace from the stripped tail before adding the period.
- **Proof method:** `scripts/test/test_npc_pass12_round10.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy (Guidance keeps its map-specific branches with the same fixes). This is code/test proof, not Play proof.
- **Fix commit:** `aabd262c`
- **Test:** `scripts/test/test_npc_pass12_round10.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
