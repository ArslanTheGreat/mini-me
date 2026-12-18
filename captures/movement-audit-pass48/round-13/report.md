# Movement audit pass 48 round 13 (TEST ONLY)

Fix commit: 647c98ddd

Round 13: PlayerMoves JumpRequest - PlayerMoves JumpRequest read player.Character and called FindFirstChildOfClass without checking character was an Instance; a non-Instance truthy value errored. PlayerMoves JumpRequest now clears a non-Instance player.Character to nil before FindFirstChildOfClass so a bad body returns. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
