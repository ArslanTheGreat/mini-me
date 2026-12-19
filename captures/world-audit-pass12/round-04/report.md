# World audit pass 12 round 04 (TEST ONLY)

Fix commit: 4e143368

Round 04: PhotoHelper clamps shot distance and height. shoot() accepted any finite distance and height, so a negative distance put the camera behind the target and a huge height put it out of the map. The fix is: clamp distance to 2..200 and height to 0.5..50 after finiteNumber, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
