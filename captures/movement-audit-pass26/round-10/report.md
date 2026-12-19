# Movement audit pass 26 round 10 (TEST ONLY)

Fix commit: c65849e5

Round 10: SprintWind.setGaleRate rejects non-finite emitter lifetime. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Long Wind cast: the 6.0 s gale emitter rate is unchanged; probe a NaN or inf lifetime and Rate stays finite instead of NaN.
