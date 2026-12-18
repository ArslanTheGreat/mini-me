# Movement audit pass 32 round 19 (TEST ONLY)

Fix commit: 5cf438bf

Round 19: SprintWind.follow - SprintWind.follow requires a BasePart HumanoidRootPart. Fault: A Folder named HumanoidRootPart passed the truthy check and errored on AssemblyLinearVelocity. Fix: follow requires root:IsA("BasePart") before movementDirection reads its velocity. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint with wind on; a Folder root does not move the host. Check sprint wind and stride in clips 8865 to 8868.
