# World audit pass 22 round 17 (TEST ONLY)

Fix commit: f85a4be87

Round 17: TravelDoors.watchArrival accepted any Instance as player, so a non-Player errored on CharacterAdded. Now returns unless player is a Player. Test `scripts/test/test_world_pass22_round17.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 22 check in Studio Play on TahaLaptop.
