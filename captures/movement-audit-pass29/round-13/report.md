# Movement audit pass 29 round 13 (TEST ONLY)

Fix commit: 167a1e5b

Round 13: armFrame resets a non-finite speed to 0 before comparing it with ARMS.minSpeed. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint with arms: the extra arm swing comes in only at speed; an infinite velocity probe does not trigger it. Check stride and arms in clips 8865 to 8868.
