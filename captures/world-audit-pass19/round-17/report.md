# World audit pass 19 round 17 (TEST ONLY)

Fix commit: 2117eba6b

Round 17: CreatureLife.safeWaypoint ran eight waypoint tries on any home and range, so a bad value repeated the same guarded failure. CreatureLife.safeWaypoint returns home unless home is a Vector3 and range is a finite non-negative number. Test `scripts/test/test_world_pass19_round17.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 19 check in Studio Play on TahaLaptop.
