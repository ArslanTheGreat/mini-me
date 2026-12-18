# Movement audit pass 43 round 04 (TEST ONLY)

Fix commit: 44971f97

Round 04: PlayerMoves.forwardHeld magnitude. PlayerMoves.forwardHeld sanitizes MoveDirection magnitude before the forward check. Fault: A non-number or non-finite MoveDirection magnitude could pass the forward check or error in forwardHeld; forwardHeld now normalizes the magnitude before comparing it with 0.1. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, vault and wall check; a bad MoveDirection magnitude reads as not forward and never errors. Check in clips 8865 to 8868.
