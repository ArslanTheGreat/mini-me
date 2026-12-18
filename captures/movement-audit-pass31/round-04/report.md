# Movement audit pass 31 round 04 (TEST ONLY)

Fix commit: bb9dd9da

Round 04: MoveClip.pose sanitizes dir fields. Fault: A string hip or shoulder errored in the sine phase and a NaN lean wrote a non-finite root rotation. Fix: pose rebuilds the dir table with sanitized hip, shoulder, swing and lean values after the upgrade branch. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe pose; a bad direction field probe keeps finite joint angles. Check knee lift and stride in clips 8865 to 8868.
