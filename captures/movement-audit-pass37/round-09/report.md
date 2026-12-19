# Movement audit pass 37 round 09 (TEST ONLY)

Fix commit: 043d17fe

Round 09: Parkour.step guards wall.top and wall.distance types before tonumber at climb start. Fault: A table or boolean wall.top or wall.distance errored inside tonumber at climb start. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Hold forward at a climbable wall; climb start stores finite top and distance from bad wall fields without error. Check in clips 8865 to 8868.
