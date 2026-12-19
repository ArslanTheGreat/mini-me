# World audit pass 13 round 08 (TEST ONLY)

Fix commit: d41a896c

Round 08: HudClient.placeStrip guards non-table panel. placeStrip read p.resources straight away, so a non-table panel argument errored before layout. placeStrip returns early unless type(p) == "table" before H.pinLeft, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 13 check in Studio Play on TahaLaptop.
