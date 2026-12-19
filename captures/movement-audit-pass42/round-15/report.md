# Movement audit pass 42 round 15 (TEST ONLY)

Fix commit: 44d0bb5d

Round 15: PlayerMoves.stepSprint dt. stepSprint guards dt type before tonumber. Fault: A table or boolean dt errored inside tonumber in stepSprint. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and boost; sprint loop reads bad dt as 0 and never errors. Check in clips 8865 to 8868.
