# NPC audit pass 9 round 03 - walkLoop snapshots its waypoint list

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop stored the caller's waypoint table by reference, so a later caller edit changed the walker's path or left entry.index past the list.
- **Fix:** copy each waypoint into a fresh path table of Vector3 values and use that table for the entry and MoveTo.
- **Proof method:** `scripts/test/test_npc_pass9_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `d45f9681`
- **Test:** `scripts/test/test_npc_pass9_round03.py`
