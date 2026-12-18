# NPC audit pass 9 round 06 - People turnBody rejects non-finite targets and home look

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.turnBody read root.Position, nearest and entry.home.LookVector directly, so a bad home CFrame or non-finite target wrote a NaN root CFrame.
- **Fix:** require a finite root Position, finite nearest dx/dz and a finite horizontal home LookVector before building the target.
- **Proof method:** `scripts/test/test_npc_pass9_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `94b0642b`
- **Test:** `scripts/test/test_npc_pass9_round06.py`
