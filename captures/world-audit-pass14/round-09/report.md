# World audit pass 14 round 09 (TEST ONLY)

Fix commit: aafe5fdd

Round 09: HudClient.placeStrip guards non-table resources. placeStrip handed p.resources straight to H.pinLeft, so a malformed resources field errored the layout bind. placeStrip now replaces a non-table resources field with an empty table before pinLeft, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 14 check in Studio Play on TahaLaptop.
