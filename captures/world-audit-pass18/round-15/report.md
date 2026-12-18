# World audit pass 18 round 15 (TEST ONLY)

Fix commit: 111e91e44

Round 15: GreatTreeRoute.flight took six numbers with no finiteness guard, so a bad value errored math.ceil and the step math. GreatTreeRoute.flight returns unless x0, y0, x1, y1, z and width are finite numbers. Test `scripts/test/test_world_pass18_round15.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
