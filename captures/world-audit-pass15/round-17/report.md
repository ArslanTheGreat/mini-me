# World audit pass 15 round 17 (TEST ONLY)

Fix commit: ca44a866

Round 17: VillageReveal.show Config.tierWeights table. Show read #Config.tierWeights raw in the clamp and the tier line, so a missing or malformed tier weight list errored the reveal card. Show now normalizes Config.tierWeights to a table with at least one entry before the clamp and the tier line. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 15 check in Studio Play on TahaLaptop.
