# Movement audit pass 35 round 02 (TEST ONLY)

Fix commit: 1d270999

Round 02: MovePose.strideFor guards speed type before tonumber. Fault: A table or boolean speed errored inside tonumber. Fix: strideFor guards speed type before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, strafe and backpedal; stride scale stays the walk row and never errors. Check in clips 8865 to 8868.
