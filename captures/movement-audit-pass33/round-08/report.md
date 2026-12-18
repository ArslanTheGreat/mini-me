# Movement audit pass 33 round 08 (TEST ONLY)

Fix commit: 77103df9

Round 08: MovePose.directionOf treats a table or boolean moveX/moveZ as 0 before tonumber. Fault: movePose.directionOf treats a table or boolean moveX/moveZ as 0 before tonumber. Fix: movePose.directionOf treats a table or boolean moveX/moveZ as 0 before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint, strafe and move backward; direction stays correct and a bad stick vector reads no direction. Check in clips 8865 to 8868.
