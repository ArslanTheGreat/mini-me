# NPC audit pass 9 round 07 - People blinkEyes skips destroyed eye frames and bad timing

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.blinkEyes wrote Size on every stored eye frame even after the face was destroyed, and used non-finite entry clock or phase in the cycle.
- **Fix:** sanitize clock and phase with finite() and write only eye frames that still have a Parent.
- **Proof method:** `scripts/test/test_npc_pass9_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `94b0642b`
- **Test:** `scripts/test/test_npc_pass9_round07.py`
