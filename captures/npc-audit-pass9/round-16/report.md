# NPC audit pass 9 round 16 - TalkBox.short drops a long punctuation-only cut

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.short cut a long line to 45 chars, stripped trailing punctuation and appended a stop even when the cut became empty, so a line whose cut was only commas became a lone full stop.
- **Fix:** when the cleaned cut is empty, return an empty line so TalkBox.say drops it.
- **Proof method:** `scripts/test/test_npc_pass9_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `a8cb6510`
- **Test:** `scripts/test/test_npc_pass9_round16.py`
