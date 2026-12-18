# World audit pass 12 round 17 (TEST ONLY)

Fix commit: db5579f0

Round 17: Claim.collect requires finite pending amount. collect() tested plot.pending < 0.5, so a NaN pending passed the test and errored math.floor, and an infinite pending paid an infinite amount. The fix is: require plot.pending to be a finite number before the 0.5 test and math.floor, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
