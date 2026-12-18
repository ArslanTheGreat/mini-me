# Movement audit pass 29 round 18 (TEST ONLY)

Fix commit: 9b80911e

Round 18: play replaces a non-table payload with an empty table before reading seconds. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Trigger Gale with a valid or bad payload: the 6.0 s wind still plays with the default when the payload is not a table. Check sprint wind in clips 8865 to 8868.
