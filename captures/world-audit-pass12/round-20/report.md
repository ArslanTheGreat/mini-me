# World audit pass 12 round 20 (TEST ONLY)

Fix commit: 2e52f956

Round 20: Claim.simulateReturn rejects non-finite or negative hours. simulateReturn passed hours straight to math.min, so NaN flipped pending to NaN and infinite or negative hours broke the offline cap. The fix is: return "bad hours" unless hours is a finite non-negative number before math.min, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
