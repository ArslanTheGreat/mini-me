# Movement audit pass 38 round 05 (TEST ONLY)

Fix commit: 671ca50d

Round 05: SprintWind.setGaleRate Count. setGaleRate guards Count attribute type before tonumber. Fault: A table or boolean Count attribute errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and Gale boost; gale wind rate reads a bad Count attribute as zero and never errors. Check in clips 8865 to 8868.
