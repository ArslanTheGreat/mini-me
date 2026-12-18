# Movement audit pass 37 round 01 (TEST ONLY)

Fix commit: 043d17fe

Round 01: MoveStride.publish guards phase and separation operand types before tonumber. Fault: A table or boolean phase or separation errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; stride proof phase and separation stay finite and never error with bad values. Check in clips 8865 to 8868.
