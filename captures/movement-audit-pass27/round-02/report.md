# Movement audit pass 27 round 02 (TEST ONLY)

Fix commit: 9a508eb9

Round 02: MovePose.step sanitizes corrupted beat state. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint start and stop: the 0.25 s beat still leans in and settles; pass NaN or infinity as beat state via probe and the beat holds 0 instead of NaN.
