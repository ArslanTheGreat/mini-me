# NPC audit pass 9 round 09 - TownFolk.floorAt rejects a non-finite hit height

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.floorAt returned hit.Position.Y with no finite check, so a non-finite raycast hit height reached findSpot and placed a person at a bad coordinate.
- **Fix:** require hit and hit.Position and a finite numeric Y before returning the floor height.
- **Proof method:** `scripts/test/test_npc_pass9_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Fix commit:** `94b0642b`
- **Test:** `scripts/test/test_npc_pass9_round09.py`
