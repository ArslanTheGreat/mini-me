# World audit pass 12 round 16 (TEST ONLY)

Fix commit: b1a7fe1a

Round 16: WorldPaint.start requires boolean true for HG_PaintOff. Paint.start skipped the whole paint pass on any truthy HG_PaintOff attribute, so a saved string or number left the world unpainted. The fix is: require the attribute to be boolean true, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
