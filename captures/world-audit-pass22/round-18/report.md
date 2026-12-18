# World audit pass 22 round 18 (TEST ONLY)

Fix commit: f85a4be87

Round 18: FloorPatch.slab accepted a non-finite CFrame, so a patch part was built at a bad position. Now returns nil unless cf is finite. Test `scripts/test/test_world_pass22_round18.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 22 check in Studio Play on TahaLaptop.
