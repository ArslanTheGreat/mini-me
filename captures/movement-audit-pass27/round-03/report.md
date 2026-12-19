# Movement audit pass 27 round 03 (TEST ONLY)

Fix commit: 14b28ffa

Round 03: MovePose.step sanitizes stored sprint and speed before easing. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and stop: the eased lean and speed still track the gear; probe NaN or infinity in stored sprint or speed and the pose stays finite.
