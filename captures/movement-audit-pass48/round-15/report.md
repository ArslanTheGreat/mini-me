# Movement audit pass 48 round 15 (TEST ONLY)

Fix commit: 647c98ddd

Round 15: PlayerMoves.stepSprint character - PlayerMoves.stepSprint read player.Character and called FindFirstChild without checking character was an Instance; a non-Instance truthy value errored. PlayerMoves.stepSprint now clears a non-Instance player.Character to nil before FindFirstChild and the root checks. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
