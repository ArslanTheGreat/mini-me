# Movement audit pass 41 round 15 (TEST ONLY)

Fix commit: 8ce7b55a

Round 15: PlayerMoves.stepSprint plan.lift. stepSprint guards plan.lift type before climb arithmetic. Fault: A table or boolean plan.lift errored in climb arithmetic. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Climb and mantle; climb lift reads bad plan.lift as 0 and never errors. Check in clips 8865 to 8868.
