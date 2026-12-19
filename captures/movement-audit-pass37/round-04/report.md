# Movement audit pass 37 round 04 (TEST ONLY)

Fix commit: 043d17fe

Round 04: MovementClips.choose guards wishWorld table X and Z field types before tonumber. Fault: A table or boolean X or Z field on a wishWorld table errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe; clip choice stays forward on bad wish fields and never errors. Check in clips 8865 to 8868.
