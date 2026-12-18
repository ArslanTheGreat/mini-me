# World audit pass 10 round 09 (TEST ONLY)

Fix commit: 7a663326

Round 09: PhotoHelper head-room and sight rays ignore water. The `shoot` ray params now set `IgnoreWater = true` before both the head-room and sight-line rays, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 10 check in Studio Play on TahaLaptop.
