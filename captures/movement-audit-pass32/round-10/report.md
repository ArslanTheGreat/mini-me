# Movement audit pass 32 round 10 (TEST ONLY)

Fix commit: b66be9c7

Round 10: Parkour.wallNormal - Parkour.wallNormal returns zero components for a non-table wall. Fault: wallTilt(5) indexed wall.normal on a number and errored. Fix: wallNormal returns 0, 0, 0 for a non-table wall before reading wall.normal. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Hold forward into a wall; a bad wall probe reads tilt 0 and no climb. Check planted feet and stride in clips 8865 to 8868.
