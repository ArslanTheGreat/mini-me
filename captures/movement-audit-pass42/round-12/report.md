# Movement audit pass 42 round 12 (TEST ONLY)

Fix commit: 44d0bb5d

Round 12: MovePoseRunner.publishFeel moveX. publishFeel guards moveX type before tonumber. Fault: A table or boolean moveX errored inside tonumber in publishFeel. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe; feel side reads bad moveX as 0 and never errors. Check in clips 8865 to 8868.
