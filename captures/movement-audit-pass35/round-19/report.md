# Movement audit pass 35 round 19 (TEST ONLY)

Fix commit: 5ced9d3c

Round 19: MoveClip.sideAngle guards lat and speed operand types before tonumber. Fault: A table or boolean lat or speed errored inside tonumber. Fix: sideAngle guards lat and speed operand types before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint strafing; side angle stays zero on bad operands and never errors. Check in clips 8865 to 8868.
