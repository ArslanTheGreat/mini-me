# Movement audit pass 43 round 05 (TEST ONLY)

Fix commit: 44971f97

Round 05: PlayerMoves.stepSprint wall probe axes. PlayerMoves.stepSprint wall probe guards MoveDirection X and Z before the flat length. Fault: Non-number or non-finite MoveDirection X and Z values could reach the wall-probe math in stepSprint; stepSprint now normalizes both components before the flat length. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Wall run and climb probe; bad MoveDirection X and Z read as 0 before the flat length. Check in clips 8865 to 8868.
