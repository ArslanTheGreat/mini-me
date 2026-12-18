# Movement audit pass 43 round 09 (TEST ONLY)

Fix commit: 8bed3347

Round 09: StancePoseRunner.hipBend. StancePoseRunner.applyPose guards row.hipBend before math.rad. Fault: A table or boolean hipBend in a stance row reached math.rad in applyPose; applyPose now normalizes hipBend to a finite number before the hip loop. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and crawl; a bad stance hip bend reads as 0 before both hip joints write. Check in clips 8865 to 8868.
