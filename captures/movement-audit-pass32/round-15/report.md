# Movement audit pass 32 round 15 (TEST ONLY)

Fix commit: 7ae3ac3a

Round 15: MoveFeel.armFrame - MoveFeel.armFrame requires a BasePart HumanoidRootPart. Fault: A Folder named HumanoidRootPart passed the truthy check and errored on AssemblyLinearVelocity. Fix: armFrame clears a non-BasePart root to nil before the rig gate. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint with sprint arms; a Folder root reads no arm frame. Check sprint swing in clips 8865 to 8868.
