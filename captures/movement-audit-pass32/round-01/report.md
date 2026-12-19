# Movement audit pass 32 round 01 (TEST ONLY)

Fix commit: d784ea0a

Round 01: MovePose.alpha - MovePose.alpha rejects a non-number dt. Fault: A string, table or boolean dt reached the `dt <= 0` compare and errored. Fix: alpha checks type(dt) before the compare and returns 0 for a non-number. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn left and right at walk and sprint; a bad dt probe holds the pose still. Check lean into turn and stride in clips 8865 to 8868.
