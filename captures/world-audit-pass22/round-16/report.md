# World audit pass 22 round 16 (TEST ONLY)

Fix commit: f85a4be87

Round 16: TravelDoors.buildDoor indexed door.here with no guard, so a door table without a Vector3 here errored. Now returns nil unless door.here is a finite Vector3. Test `scripts/test/test_world_pass22_round16.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 22 check in Studio Play on TahaLaptop.
