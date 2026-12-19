# Movement audit pass 42 round 13 (TEST ONLY)

Fix commit: 44d0bb5d

Round 13: MovePoseRunner.publishFeel moveZ. publishFeel guards moveZ type before tonumber. Fault: A table or boolean moveZ errored inside tonumber in publishFeel. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and backpedal; feel side reads bad moveZ as 0 and never errors. Check in clips 8865 to 8868.
