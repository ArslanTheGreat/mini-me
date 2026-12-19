# Movement audit pass 30 round 01 (TEST ONLY)

Fix commit: 8eb45b4f

Round 01: MovePose.directionOf sanitizes non-number, NaN and infinite moveX/moveZ and returns nil, nil for a bad vector. Fault: a string, NaN or infinite move operand errored or returned a direction. Fix: directionOf reads tonumber and finite checks on both operands before the magnitude test. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn left and right at walk and sprint; a bad stick vector reads no direction. Check lean into turn and reversal in clips 8865 to 8868.
