# NPC audit pass 11 round 12 - TalkBox.short clears punctuation-only short text

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.short turned a short input made only of comma, semicolon or colon into a lone full stop because it stripped the punctuation to empty and then appended a period.
- **Fix:** append the period only when the stripped text is not empty.
- **Proof method:** `scripts/test/test_npc_pass11_round12.py` failed on the pre-fix tree and passed after the fix. Changed BETA NPC source was synced to its projects/hidden-gems map copy. This is code/test proof, not Play proof.
- **Fix commit:** `850c5bf3`
- **Test:** `scripts/test/test_npc_pass11_round12.py`
- **Before fix:** exit 1 (source assertion failed)
- **After fix:** exit 0 (pass; headless behaviour also runs when a Luau binary is present)
