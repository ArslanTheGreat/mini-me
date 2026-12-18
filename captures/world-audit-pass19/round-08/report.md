# World audit pass 19 round 08 (TEST ONLY)

Fix commit: 2117eba6b

Round 08: WorldPaint.classifyBuilt read p.Name, p.Size and p.Color straight off any value, so a non-BasePart errored the built classifier. WorldPaint.classifyBuilt returns the stone palette unless p is an Instance BasePart. Test `scripts/test/test_world_pass19_round08.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 19 check in Studio Play on TahaLaptop.
