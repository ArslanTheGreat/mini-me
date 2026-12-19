# Movement audit pass 29 round 20 (TEST ONLY)

Fix commit: 9b80911e

Round 20: canClimb adds non-finite checks to the distance and top comparisons before the reach and maxTop bounds. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb a wall: a finite wall still climbs; a NaN or infinite distance or top is rejected. Check climb in clips 8865 to 8868.
