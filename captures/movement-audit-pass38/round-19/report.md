# Movement audit pass 38 round 19 (TEST ONLY)

Fix commit: 79890cf2

Round 19: FootIK.targetFor foot fields. targetFor guards foot X, Y and Z field types before tonumber. Fault: A table or boolean X, Y or Z field on a table foot errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and strafe; foot IK target reads bad table foot fields as zero and never errors. Check in clips 8865 to 8868.
