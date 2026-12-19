# Movement audit pass 43 round 11 (TEST ONLY)

Fix commit: 8bed3347

Round 11: StancePoseRunner.neckPitch. StancePoseRunner.applyPose guards row.neckPitch before math.rad. Fault: A table or boolean neckPitch in a stance row reached math.rad in applyPose; applyPose now normalizes neckPitch to a finite number before the neck joint write. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and crawl; a bad stance neck pitch reads as 0 before the neck joint write. Check in clips 8865 to 8868.
