# Movement audit pass 38 round 09 (TEST ONLY)

Fix commit: 671ca50d

Round 09: SprintWind.evaluate burst attribute. evaluate guards the HG_SprintBurst attribute type before tonumber. Fault: A table or boolean HG_SprintBurst attribute errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint burst; wind evaluate reads a bad burst attribute as zero and never errors. Check in clips 8865 to 8868.
