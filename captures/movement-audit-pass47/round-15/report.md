# Movement audit pass 47 round 15 (TEST ONLY)

Fix commit: 1ab8a19f4

Round 15: StancePoseRunner.pivotRotate - StancePoseRunner.pivotRotate guards the angle but reads base.Position directly; a non-CFrame base errors inside the render step. StancePoseRunner.pivotRotate now returns CFrame.identity when base is not a CFrame before reading base.Position. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
