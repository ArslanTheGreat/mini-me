# NPC audit pass 9 round 15 - NpcTalk sanitizes corrupted talk counters

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk read HG_TalkCount and HG_TalkClosed with or 0 and added 1, so a string, NaN, infinite or negative stored value errored or corrupted the counter.
- **Fix:** safeCount returns a finite non-negative floored number or 0, and both counters use it before adding one.
- **Proof method:** `scripts/test/test_npc_pass9_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `a8cb6510`
- **Test:** `scripts/test/test_npc_pass9_round15.py`
