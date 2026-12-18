# NPC audit pass 9 round 05 - animateIdle skips a destroyed or missing root

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** animateIdle read entry.root.Position directly for attentive breathing and head look, so a stander whose HumanoidRootPart was gone errored every heartbeat.
- **Fix:** compute rootPos only from a parented root with finite Position and use it for attentive and head look.
- **Proof method:** `scripts/test/test_npc_pass9_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `d45f9681`
- **Test:** `scripts/test/test_npc_pass9_round05.py`
