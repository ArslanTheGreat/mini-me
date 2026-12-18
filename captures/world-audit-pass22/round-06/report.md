# World audit pass 22 round 06 (TEST ONLY)

Fix commit: f85a4be87

Round 06: Clutter.timberProp accepted a CFrame with a NaN or infinite position, so parts were built at a bad position. Now also rejects a CFrame whose position is not finite. Test `scripts/test/test_world_pass22_round06.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 22 check in Studio Play on TahaLaptop.
