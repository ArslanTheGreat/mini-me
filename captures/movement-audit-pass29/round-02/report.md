# Movement audit pass 29 round 02 (TEST ONLY)

Fix commit: eb5fcc77

Round 02: turnToward sanitizes from and to inline before the shortest yaw step, keeping the function's line anchors. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn in place and while moving: the body turns the short way at 360 deg/s; bad endpoints stay finite. Check lean into turn and reversal in clips 8865 to 8868.
