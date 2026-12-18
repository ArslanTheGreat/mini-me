# World audit pass 18 round 17 (TEST ONLY)

Fix commit: 111e91e44

Round 17: CreatureLife.inArea had no type or finiteness guard on home, point and range, so a bad value errored the clamp or produced a NaN edge. CreatureLife.inArea returns point unless home and point are finite Vector3 values and range is a finite non-negative number. Test `scripts/test/test_world_pass18_round17.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
