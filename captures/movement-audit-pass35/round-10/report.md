# Movement audit pass 35 round 10 (TEST ONLY)

Fix commit: 1d270999

Round 10: MovePose.legDirection guards lifted, axisRight and axisForward operand types before tonumber. Fault: A table or boolean lift or axis operand errored inside tonumber. Fix: legDirection guards lifted, axisRight and axisForward operand types before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; leg direction stays finite and never errors. Check in clips 8865 to 8868.
