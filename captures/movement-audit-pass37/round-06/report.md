# Movement audit pass 37 round 06 (TEST ONLY)

Fix commit: 043d17fe

Round 06: Parkour.canClimb guards normal x, y and z component types before tonumber. Fault: A table or boolean normal component errored inside tonumber in canClimb. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk into a wall; canClimb reads bad normal components as zero and never errors. Check in clips 8865 to 8868.
