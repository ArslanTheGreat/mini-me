# World audit pass 22 round 15 (TEST ONLY)

Fix commit: f85a4be87

Round 15: TravelDoors.piece accepted a non-finite size or CFrame, so a door part reached the engine with bad values. Now returns nil unless size and at are finite. Test `scripts/test/test_world_pass22_round15.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 22 check in Studio Play on TahaLaptop.
