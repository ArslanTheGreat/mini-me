# Movement audit pass 42 round 09 (TEST ONLY)

Fix commit: 44d0bb5d

Round 09: MovePoseRunner.stepLiftTarget speed. stepLiftTarget guards speed type before tonumber. Fault: A table or boolean speed errored inside tonumber in stepLiftTarget. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint step lift; bad speed reads as 0 and never errors. Check in clips 8865 to 8868.
