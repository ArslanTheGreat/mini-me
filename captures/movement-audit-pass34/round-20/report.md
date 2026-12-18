# Movement audit pass 34 round 20 (TEST ONLY)

Fix commit: 4f7b2c7f

Round 20: SprintWind.startBurst - SprintWind.startBurst sanitizes a NaN, infinite or negative Count. Fault: A corrupted emitter Count errored in Emit and poisoned the counters. Fix: startBurst clamps a non-finite or negative Count to 0 before Emit. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the foot IK, arm proof rounding, parkour plan, jump bind and sprint wind stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
