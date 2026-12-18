# Movement audit pass 37 round 08 (TEST ONLY)

Fix commit: 043d17fe

Round 08: Parkour.canClimb guards wall.top type before tonumber. Fault: A table or boolean wall.top errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk into a wall; canClimb rejects a bad top and never errors. Check in clips 8865 to 8868.
