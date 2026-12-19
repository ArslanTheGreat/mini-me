# Movement audit pass 46 round 17 (TEST ONLY)

Fix commit: 70cc25629

Round 17: SprintWind.pointEmission - SprintWind.pointEmission reads ring.frontEmit on a non-table ring; it now normalizes a non-table ring to an empty table before the point branches. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
