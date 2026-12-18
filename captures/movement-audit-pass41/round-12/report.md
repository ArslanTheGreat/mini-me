# Movement audit pass 41 round 12 (TEST ONLY)

Fix commit: 298feb9e

Round 12: MovePoseRunner.easeFov outSprint. easeFov guards state.outSprint type before arithmetic. Fault: A table or boolean state.outSprint errored in target arithmetic. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint; camera FOV reads bad state.outSprint as 0 and never errors. Check in clips 8865 to 8868.
