# Movement audit pass 35 round 11 (TEST ONLY)

Fix commit: 410f95de

Round 11: Parkour.wallNormal guards normal x, y and z component types before tonumber. Fault: A table or boolean normal component errored inside tonumber in wallTilt. Fix: wallNormal guards normal x, y and z component types before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint into a wall; wall tilt reads safely and never errors. Check in clips 8865 to 8868.
