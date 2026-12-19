# Movement audit pass 37 round 14 (TEST ONLY)

Fix commit: e3835f1c

Round 14: FootIK.step guards dt type before tonumber. Fault: A table or boolean dt errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and land; foot IK timers stay unchanged on bad dt and never error. Check in clips 8865 to 8868.
