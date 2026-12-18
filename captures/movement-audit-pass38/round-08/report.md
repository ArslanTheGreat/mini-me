# Movement audit pass 38 round 08 (TEST ONLY)

Fix commit: 671ca50d

Round 08: SprintWind.evaluate gale attributes. evaluate guards the gale attribute types before tonumber. Fault: A table or boolean HG_GaleUntil or HG_GaleVisualUntil attribute errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint and Gale boost; wind evaluate reads bad gale timers as zero and never errors. Check in clips 8865 to 8868.
