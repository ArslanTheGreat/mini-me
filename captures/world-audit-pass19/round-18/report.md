# World audit pass 19 round 18 (TEST ONLY)

Fix commit: 2117eba6b

Round 18: DeepGates.travel guarded player but not promptName before indexing ROUTES, so a non-string prompt name could error the route lookup. DeepGates.travel returns unless promptName is a string before the route lookup. Test `scripts/test/test_world_pass19_round18.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 19 check in Studio Play on TahaLaptop.
