# World audit pass 21 round 17 (TEST ONLY)

Fix commit: cca737b10

Round 17: ToyPalette.has looped any words into string.find, so a non-string word in the list errored the name test. ToyPalette.has skips a non-string word before string.find. Test `scripts/test/test_world_pass21_round17.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 21 check in Studio Play on TahaLaptop.
