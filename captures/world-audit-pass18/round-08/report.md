# World audit pass 18 round 08 (TEST ONLY)

Fix commit: 111e91e44

Round 08: WorldPaint.luma read c.R, c.G and c.B straight off any value, so a non-Color3 errored the brightness helper. WorldPaint.luma returns 0 unless c is a Color3. Test `scripts/test/test_world_pass18_round08.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
