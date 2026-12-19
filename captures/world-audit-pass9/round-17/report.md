# World audit pass 9 round 17 (TEST ONLY)

Fix commit: 8531713f

Round 17: make now resets a non-number or non-finite y to CloseButton.INSET before the existing position line, in BETA and the map copy. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 9 check in Studio Play on TahaLaptop.
