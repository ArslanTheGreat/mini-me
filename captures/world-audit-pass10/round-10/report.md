# World audit pass 10 round 10 (TEST ONLY)

Fix commit: ce824a8f

Round 10: VillageSnipeHud Count attribute sanitizes non-finite values. Added `countOf(btn)` that returns 0 for NaN and plus/minus infinite and floors only finite values; both attribute handlers now use it, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 10 check in Studio Play on TahaLaptop.
