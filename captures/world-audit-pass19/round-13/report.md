# World audit pass 19 round 13 (TEST ONLY)

Fix commit: 2117eba6b

Round 13: GreatTreeRoute.deck took cx, cy, cz, w and d with no finite guard before building the deck and rails. GreatTreeRoute.deck returns unless all five values are finite numbers. Test `scripts/test/test_world_pass19_round13.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 19 check in Studio Play on TahaLaptop.
