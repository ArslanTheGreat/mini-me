# Movement audit pass 48 round 19 (TEST ONLY)

Fix commit: e856c3222

Round 19: SprintWind.movementDirection - SprintWind.movementDirection checked only Instance and then read root.AssemblyLinearVelocity and root.CFrame; a Folder named HumanoidRootPart errored. SprintWind.movementDirection now returns the forward fallback when root is not a BasePart before velocity and CFrame reads. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
