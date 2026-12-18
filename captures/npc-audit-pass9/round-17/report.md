# NPC audit pass 9 round 17 - TalkBox.stopWalk refreshes a stale saved humanoid

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.stopWalk only saved a humanoid when savedHumanoid was nil, so after a respawn a new body was frozen to WalkSpeed 0 while savedHumanoid still pointed at the old body and giveWalkBack refused to restore it.
- **Fix:** refresh savedHumanoid and savedWalk when the current humanoid differs from savedHumanoid.
- **Proof method:** `scripts/test/test_npc_pass9_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `a8cb6510`
- **Test:** `scripts/test/test_npc_pass9_round17.py`
