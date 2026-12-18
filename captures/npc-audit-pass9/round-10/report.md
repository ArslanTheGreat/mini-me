# NPC audit pass 9 round 10 - TownFolk.clearAt treats non-finite transparency as blocking

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.clearAt checked part.Transparency < 1 directly, so a non-finite or non-number transparency read as clear and a person could be placed inside that part.
- **Fix:** read part.Transparency into tr and block unless tr is a finite number at least 1 and CanCollide is false.
- **Proof method:** `scripts/test/test_npc_pass9_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `fff80065`
- **Test:** `scripts/test/test_npc_pass9_round10.py`
