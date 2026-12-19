# Movement audit pass 26 round 11 (TEST ONLY)

Fix commit: 4252d95e

Round 11: Parkour.wallTilt rejects non-finite normal components. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb a vertical wall under 10 degrees: climb still starts; probe a NaN or infinite wall normal and the tilt reads 90 so no climb starts.
