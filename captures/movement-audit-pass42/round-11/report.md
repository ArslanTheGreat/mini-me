# Movement audit pass 42 round 11 (TEST ONLY)

Fix commit: 44d0bb5d

Round 11: MovePoseRunner.stepLiftTarget moveZ. stepLiftTarget guards moveZ type before tonumber. Fault: A table or boolean moveZ errored inside tonumber in stepLiftTarget. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and backpedal; step lift reads bad moveZ as 0 and never errors. Check in clips 8865 to 8868.
