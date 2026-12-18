# Movement audit pass 33 round 03 (TEST ONLY)

Fix commit: 77103df9

Round 03: MovePose.shortest treats a table or boolean from/to as 0 before tonumber. Fault: movePose.shortest treats a table or boolean from/to as 0 before tonumber. Fix: movePose.shortest treats a table or boolean from/to as 0 before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn left and right at walk and sprint; heading differences stay bounded and never error. Check in clips 8865 to 8868.
