# Movement audit pass 27 round 04 (TEST ONLY)

Fix commit: cc401118

Round 04: MovePoseRunner.turn sanitizes runner.state.speed before moving01. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Strafe and turn at a walk: the heading, arms and bank still ease from the same row; probe a NaN or infinite stored speed and moving01 clamps to 0.
