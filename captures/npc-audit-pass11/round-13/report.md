# NPC audit pass 11 round 13 - TalkBox.short trims trailing spaces left by stripped punctuation

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.short stripped a trailing comma or colon but kept the space before it, so appending a period produced a space before the dot.
- **Fix:** trim trailing whitespace after stripping the trailing punctuation before adding the final period.
- **Proof method:** `scripts/test/test_npc_pass11_round13.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `850c5bf3`
- **Test:** `scripts/test/test_npc_pass11_round13.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
