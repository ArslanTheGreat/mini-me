# Movement audit pass 31 round 03 (TEST ONLY)

Fix commit: bb9dd9da

Round 03: MovePose.easeHeadingYaw sanitizes endpoints. Fault: A string yaw errored on the addition and a NaN or infinite yaw returned a non-finite heading. Fix: easeHeadingYaw normalizes both endpoints with tonumber and finite checks before the shortest step. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn left and right at walk and sprint; a bad heading endpoint stays finite. Check lean into turn and reversal in clips 8865 to 8868.
