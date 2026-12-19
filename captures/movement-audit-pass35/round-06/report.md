# Movement audit pass 35 round 06 (TEST ONLY)

Fix commit: 1d270999

Round 06: MovePose.hipFor guards offset type before tonumber. Fault: A table or boolean foot offset errored inside tonumber. Fix: hipFor guards offset type before tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; hip pitch stays zero on a bad offset and never errors. Check in clips 8865 to 8868.
