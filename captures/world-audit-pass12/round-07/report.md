# World audit pass 12 round 07 (TEST ONLY)

Fix commit: 79ce8529

Round 07: MoodLight.capLight clamps negative brightness and range. capLight sent NaN and negative infinity to 0 but let an ordinary negative Brightness or Range through, leaving a light in a negative state. The fix is: treat b < 0 and r < 0 like the bad values and set Brightness and Range to 0, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
