# Movement audit pass 37 round 13 (TEST ONLY)

Fix commit: e3835f1c

Round 13: FootIK.targetFor guards delta type before tonumber. Fault: A table or boolean delta errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; foot target delta falls back to zero on bad type and never errors. Check in clips 8865 to 8868.
