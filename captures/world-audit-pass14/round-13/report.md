# World audit pass 14 round 13 (TEST ONLY)

Fix commit: 0529926a

Round 13: VillageReveal.show guards Config.gradeNames table. show looped ipairs(Config.gradeNames) and read #Config.gradeNames raw, so a malformed grade list errored the reveal card. show now falls back to an empty table when Config.gradeNames is not a table, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 14 check in Studio Play on TahaLaptop.
