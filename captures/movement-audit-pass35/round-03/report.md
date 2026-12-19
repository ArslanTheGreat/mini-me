# Movement audit pass 35 round 03 (TEST ONLY)

Fix commit: 1d270999

Round 03: MovePose.cadenceFor guards speed type before tonumber. Fault: A table or boolean speed errored inside tonumber. Fix: cadenceFor guards speed type before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; cadence stays zero on a bad speed and never errors. Check in clips 8865 to 8868.
