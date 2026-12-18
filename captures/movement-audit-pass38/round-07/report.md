# Movement audit pass 38 round 07 (TEST ONLY)

Fix commit: 671ca50d

Round 07: SprintWind.setGaleRate lifetime. setGaleRate guards Lifetime Min and Max field types before tonumber. Fault: A table or boolean Lifetime Min or Max field errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and Gale boost; gale wind lifetime uses zero on bad Min or Max and never errors. Check in clips 8865 to 8868.
