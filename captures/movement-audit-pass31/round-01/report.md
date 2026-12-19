# Movement audit pass 31 round 01 (TEST ONLY)

Fix commit: c66aa47d

Round 01: MovePose.step sanitizes speed and move operands. Fault: A string speed reached the lean compare, and a string or infinite moveX/moveZ errored or saturated the moving test and lean. Fix: step normalizes speed with tonumber and finite and negative guards, and normalizes moveX/moveZ before the moving multiply. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn left and right at walk and sprint; a bad speed or stick probe stays idle. Check lean into turn and stride in clips 8865 to 8868.
