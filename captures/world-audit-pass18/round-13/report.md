# World audit pass 18 round 13 (TEST ONLY)

Fix commit: 111e91e44

Round 13: FloorPatch.hasGround guarded the Vector3 type and reach but not the coordinates, so a NaN or infinite point went into the ray and overlap box. FloorPatch.hasGround returns false when any coordinate of at is NaN or infinite. Test `scripts/test/test_world_pass18_round13.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
