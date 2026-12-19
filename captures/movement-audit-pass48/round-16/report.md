# Movement audit pass 48 round 16 (TEST ONLY)

Fix commit: 647c98ddd

Round 16: PlayerMoves.stepSprint root - PlayerMoves.stepSprint accepted any truthy root then read root.CFrame and root.AssemblyLinearVelocity; a Folder named HumanoidRootPart errored. PlayerMoves.stepSprint now clears a non-BasePart root to nil before probe, CFrame and velocity reads. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
