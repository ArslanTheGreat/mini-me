# Movement audit pass 43 round 08 (TEST ONLY)

Fix commit: 8bed3347

Round 08: StancePoseRunner.torsoPitch. StancePoseRunner.applyPose guards row.torsoPitch before math.rad. Fault: A table or boolean torsoPitch in a stance row reached math.rad in applyPose; applyPose now normalizes torsoPitch to a finite number before the root joint write. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and crawl; a bad stance torso pitch reads as 0 before the root joint write. Check in clips 8865 to 8868.
