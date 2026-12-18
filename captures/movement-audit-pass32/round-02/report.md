# Movement audit pass 32 round 02 (TEST ONLY)

Fix commit: 98c486c5

Round 02: MovePose.step - MovePose.step treats a non-table input as empty. Fault: A number, string or boolean input errored on input.speed before any field guard. Fix: step replaces a non-table input with an empty table before reading speed, move and heading. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and stop; a bad input probe reads idle. Check lean into turn and stride in clips 8865 to 8868.
