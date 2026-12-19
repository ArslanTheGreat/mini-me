# World audit pass 19 round 14 (TEST ONLY)

Fix commit: 2117eba6b

Round 14: GreatTreeRoute.stairZ took x, y0, z0, y1, z1 and width with no finite guard before the step math. GreatTreeRoute.stairZ returns unless all six values are finite numbers. Test `scripts/test/test_world_pass19_round14.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 19 check in Studio Play on TahaLaptop.
