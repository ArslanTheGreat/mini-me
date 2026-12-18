# Movement audit pass 41 round 16 (TEST ONLY)

Fix commit: 8ce7b55a

Round 16: PlayerMoves.stepSprint plan.climbForward. stepSprint guards plan.climbForward type before climb arithmetic. Fault: A table or boolean plan.climbForward errored in climb arithmetic. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb and mantle; climb forward reads bad plan.climbForward as 0 and never errors. Check in clips 8865 to 8868.
