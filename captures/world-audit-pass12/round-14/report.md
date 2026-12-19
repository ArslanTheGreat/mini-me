# World audit pass 12 round 14 (TEST ONLY)

Fix commit: 3125fd34

Round 14: SeamRush.openNow rejects unknown or non-string forced tiers. openNow trusted forcedTier, so an unknown string or a number built a vein with no known name and fell through lookup tables. The fix is: clear tierId to nil unless it is a string listed in SeamRush.NAMES before picking a tier, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
