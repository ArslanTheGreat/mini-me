# Movement audit pass 43 round 12 (TEST ONLY)

Fix commit: 8bed3347

Round 12: StancePoseRunner.pivotRotate angle. StancePoseRunner.pivotRotate guards the angle before CFrame.Angles. Fault: A table or boolean angle passed to pivotRotate reached CFrame.Angles; pivotRotate now normalizes angle to a finite number before using the pivot. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Crouch and prone; a bad pivot angle reads as 0 before CFrame.Angles. Check in clips 8865 to 8868.
