# Movement audit pass 26 round 18 (TEST ONLY)

Fix commit: 2c611b78

Round 18: MovePoseRunner.stepLiftTarget rejects non-finite move input. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Step onto a 0.15 to 0.6 stud rise: the 0.18 stud lift is unchanged; probe NaN or infinite move input and the lift reads 0 with no NaN ray origin.
