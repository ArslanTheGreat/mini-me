# Movement audit pass 43 round 17 (TEST ONLY)

Fix commit: c18597ec

Round 17: MoveStride.writeLeg axes. MoveStride.writeLeg guards axisRight and axisForward before the anchor arithmetic. Fault: Non-number axisRight or axisForward values could reach the anchor arithmetic in writeLeg before MovePose.legDirection; writeLeg now normalizes both axis operands to finite numbers. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Backward and strafing stride; bad axis values fall back to 0 and 1 before anchor arithmetic. Check in clips 8865 to 8868.
