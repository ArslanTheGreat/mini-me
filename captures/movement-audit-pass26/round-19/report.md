# Movement audit pass 26 round 19 (TEST ONLY)

Fix commit: 2c611b78

Round 19: MovePoseRunner.publishFeel rejects non-finite move input. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Strafe left and right: HG_PoseSide still reads +1 and -1; probe NaN or infinite move input and HG_PoseSide reads 0.
