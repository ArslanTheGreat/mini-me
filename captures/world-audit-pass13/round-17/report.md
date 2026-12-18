# World audit pass 13 round 17 (TEST ONLY)

Fix commit: cb7d0a4a

Round 17: SeamRush.start guards cavern table. start() read cavern.TIERS directly, so a missing or non-table cavern errored before the tier loop. start() requires type(cavern) == "table" and type(cavern.TIERS) == "table" before reading tiers, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 13 check in Studio Play on TahaLaptop.
