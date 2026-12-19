# Movement audit pass 28 round 11 (TEST ONLY)

Fix commit: 09d4d504

Round 11: step sanitizes state.airTime and state.airPeak before the wasAir landing block. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Jump and land on flat ground and stairs: dust and crater still fire; a corrupted air tracker probe still lands. Check planted feet on landing in MP4 clips 8865 to 8868.
