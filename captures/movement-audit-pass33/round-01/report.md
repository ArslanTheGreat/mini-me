# Movement audit pass 33 round 01 (TEST ONLY)

Fix commit: 77103df9

Round 01: MovePose.ease treats a table or boolean current/target as 0 before tonumber. Fault: movePose.ease treats a table or boolean current/target as 0 before tonumber. Fix: movePose.ease treats a table or boolean current/target as 0 before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn and ease through walk, sprint and slide poses; pose easing stays smooth at normal frame times. Check in clips 8865 to 8868.
