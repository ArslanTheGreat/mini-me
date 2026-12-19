# Movement audit pass 33 round 04 (TEST ONLY)

Fix commit: 77103df9

Round 04: MovePose.turnToward treats a table or boolean from/to as 0 before tonumber. Fault: movePose.turnToward treats a table or boolean from/to as 0 before tonumber. Fix: movePose.turnToward treats a table or boolean from/to as 0 before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn left and right at walk and sprint; heading turns stay finite and never error. Check in clips 8865 to 8868.
