# Movement audit pass 38 round 06 (TEST ONLY)

Fix commit: 671ca50d

Round 06: SprintWind.startBurst Count. startBurst guards Count attribute type before tonumber. Fault: A table or boolean Count attribute errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint burst and Gale; burst wind start reads a bad Count attribute as zero and never errors. Check in clips 8865 to 8868.
