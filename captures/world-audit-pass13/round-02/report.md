# World audit pass 13 round 02 (TEST ONLY)

Fix commit: e5839569

Round 02: SeamWalk.pullOut falls back to 0,0,0 for non-finite home. pullOut returned hx, hz even when the home point was NaN or infinite, teleporting the body to an unusable point. pullOut returns home only when hx and hz are finite numbers, else 0, 0, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 13 check in Studio Play on TahaLaptop.
