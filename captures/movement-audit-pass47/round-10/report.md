# Movement audit pass 47 round 10 (TEST ONLY)

Fix commit: db38eaebb

Round 10: Locomotion.pick - Locomotion.pick checks humanoid and reads root velocity without a BasePart check; a Folder in the root slot errors on AssemblyLinearVelocity before returning walk or run. Locomotion.pick now returns idle when root is missing or not a BasePart before reading AssemblyLinearVelocity. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
