# Movement audit pass 40 round 20 (TEST ONLY)

Fix commit: MERGEHASH

Round 20: MovePoseRunner.turn stored headingSigned. turn guards stored runner.headingSigned type, numeric string and finiteness before arithmetic. Fault: A table or boolean stored runner.headingSigned errored in heading arithmetic. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, strafe and backward; turn reads bad stored headingSigned as 0 and never errors. Check in clips 8865 to 8868.
