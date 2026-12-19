# Movement audit pass 43 round 10 (TEST ONLY)

Fix commit: 8bed3347

Round 10: StancePoseRunner.hipOffset. StancePoseRunner.applyPose guards row.hipOffset before targetHip. Fault: A table or boolean hipOffset in a stance row errored in the targetHip addition; applyPose now normalizes hipOffset to a finite number before the addition. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and crawl; a bad stance hip offset reads as 0 before targetHip adds it. Check in clips 8865 to 8868.
