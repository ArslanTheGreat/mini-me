# Movement audit pass 48 round 11 (TEST ONLY)

Fix commit: 62bea8f1d

Round 11: Landing.start watch root - Landing.start local watch(char) read root.Position.Y and root.AssemblyLinearVelocity.Y without checking the root was a BasePart; a Folder named HumanoidRootPart errored. Landing.start watch now returns when the waited root is not a BasePart before Position and velocity reads. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
