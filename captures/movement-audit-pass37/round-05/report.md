# Movement audit pass 37 round 05 (TEST ONLY)

Fix commit: 043d17fe

Round 05: MovementClips.choose guards facing table X and Z field types before tonumber. Fault: A table or boolean X or Z field on a facing table errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Turn and backpedal; clip choice stays forward on bad facing fields and never errors. Check in clips 8865 to 8868.
