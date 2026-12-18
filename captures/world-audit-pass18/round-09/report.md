# World audit pass 18 round 09 (TEST ONLY)

Fix commit: 111e91e44

Round 09: WorldPaint.runBatch looped ipairs(names) straight away, so a non-table names argument errored the batch run. WorldPaint.runBatch returns 0 unless names is a table. Test `scripts/test/test_world_pass18_round09.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 18 check in Studio Play on TahaLaptop.
