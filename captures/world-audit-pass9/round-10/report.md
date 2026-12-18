# World audit pass 9 round 10 (TEST ONLY)

Fix commit: 6719d95b

Round 10: Light.start now returns early once started and sets started only after the build and Light.check(), in BETA and the map copy. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 9 check in Studio Play on TahaLaptop.
