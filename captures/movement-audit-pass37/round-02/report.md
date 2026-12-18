# Movement audit pass 37 round 02 (TEST ONLY)

Fix commit: 043d17fe

Round 02: MoveStride.publish guards cadence and speed operand types before tonumber. Fault: A table or boolean cadence or speed errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; stride cadence and speed proof stay finite and never error. Check in clips 8865 to 8868.
