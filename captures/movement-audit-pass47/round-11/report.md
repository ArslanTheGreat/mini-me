# Movement audit pass 47 round 11 (TEST ONLY)

Fix commit: 1ab8a19f4

Round 11: PlayerMoves.humanoid - PlayerMoves.humanoid reads player.Character and calls FindFirstChildOfClass; a non-Instance Character value errors before the frame guards can run. PlayerMoves.humanoid now returns nil when player.Character is not an Instance before FindFirstChildOfClass. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
