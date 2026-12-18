# Movement audit pass 34 round 05 (TEST ONLY)

Fix commit: 58c86248

Round 05: StancePoseRunner.applyPose - StancePoseRunner.applyPose sanitizes a corrupted live HipHeight. Fault: A non-number, NaN or infinite live HipHeight errored on the target subtraction. Fix: applyPose reads liveHip and treats a non-number or non-finite value as needing the target. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, jump, crouch and prone with a bad probe; the movement pose, clip phase, stamina bar and stance hip stay finite. Check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
