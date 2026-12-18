# World audit pass 18 round 10 (TEST ONLY)

Fix commit: 111e91e44

Round 10: Clutter.blocked checked only typeof(pos), so a NaN or infinite Vector3 passed the corridor test and poisoned placement. Clutter.blocked treats a Vector3 with a non-finite coordinate as blocked. Test `scripts/test/test_world_pass18_round10.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
