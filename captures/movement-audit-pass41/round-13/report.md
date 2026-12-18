# Movement audit pass 41 round 13 (TEST ONLY)

Fix commit: 298feb9e

Round 13: MovePoseRunner.turn move operands. turn guards moveX and moveZ types before arithmetic. Fault: A table or boolean moveX or moveZ errored in moving arithmetic. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, strafe and backward; turn reads bad moveX or moveZ as 0 and never errors. Check in clips 8865 to 8868.
