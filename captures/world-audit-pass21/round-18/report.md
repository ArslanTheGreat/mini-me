# World audit pass 21 round 18 (TEST ONLY)

Fix commit: cca737b10

Round 18: TravelDoors._corral checked types but not finiteness, so a NaN or infinite size or position reached the part properties. TravelDoors._corral also rejects non-finite size and position coordinates before creating the part. Test `scripts/test/test_world_pass21_round18.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 21 check in Studio Play on TahaLaptop.
