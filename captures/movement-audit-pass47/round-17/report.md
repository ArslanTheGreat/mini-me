# Movement audit pass 47 round 17 (TEST ONLY)

Fix commit: 2684b3dd0

Round 17: MoveStride.pivotApply - MoveStride.pivotApply multiplies base, rotation and pivot with no type guard; a bad base or pivot from a stale rig errors in the render loop. MoveStride.pivotApply now returns CFrame.identity unless base and rotation are CFrames and pivot is a Vector3. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
