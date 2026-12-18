# World audit pass 19 round 10 (TEST ONLY)

Fix commit: 2117eba6b

Round 10: WorldPaint.classifyDark read p.Name and p.Position straight off any value, so a non-BasePart errored the dark classifier. WorldPaint.classifyDark returns shadow slate unless p is an Instance BasePart. Test `scripts/test/test_world_pass19_round10.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 19 check in Studio Play on TahaLaptop.
