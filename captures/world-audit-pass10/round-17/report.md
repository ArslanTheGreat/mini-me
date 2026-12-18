# World audit pass 10 round 17 (TEST ONLY)

Fix commit: b4e82598

Round 17: WorldMotionClient registers each part once before the delayed collect. Added a weak-key `registered` set in `addPart`; a part already seen returns before classification, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 10 check in Studio Play on TahaLaptop.
