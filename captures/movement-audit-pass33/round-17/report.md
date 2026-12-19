# Movement audit pass 33 round 17 (TEST ONLY)

Fix commit: 897647f6

Round 17: FootDust.landingSurface requires the root to be a BasePart before reading Position. Fault: footDust.landingSurface requires the root to be a BasePart before reading Position. Fix: footDust.landingSurface requires the root to be a BasePart before reading Position. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Jump and land on village ground; the landing cloud and surface read work with the stock R6 body. Check in clips 8865 to 8868.
