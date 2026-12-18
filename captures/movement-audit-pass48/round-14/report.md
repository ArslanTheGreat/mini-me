# Movement audit pass 48 round 14 (TEST ONLY)

Fix commit: 647c98ddd

Round 14: PlayerMoves JumpRequest root - PlayerMoves JumpRequest read root.AssemblyLinearVelocity after only a truthy root check; a Folder named HumanoidRootPart errored on the air jump. PlayerMoves JumpRequest now clears a non-BasePart root to nil before reading velocity and writing the jump velocity. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
