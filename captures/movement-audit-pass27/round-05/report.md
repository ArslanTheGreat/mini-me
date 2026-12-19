# Movement audit pass 27 round 05 (TEST ONLY)

Fix commit: 0daecba5

Round 05: MovePoseRunner.tick sanitizes non-finite Humanoid.MoveDirection components. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, strafe and back up: the pose and step lift follow the stick; probe a NaN or infinite MoveDirection axis and the pose receives 0 on that axis.
