# World audit pass 18 round 14 (TEST ONLY)

Fix commit: 111e91e44

Round 14: GreatTreeRoute.bridge took seven numbers with no finiteness guard and divided by a zero-length span through dir.Unit. GreatTreeRoute.bridge adds a finiteNumber helper; returns unless all six ends and width are finite numbers and the span is above 0.001. Test `scripts/test/test_world_pass18_round14.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
