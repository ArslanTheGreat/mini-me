# Movement audit pass 38 round 04 (TEST ONLY)

Fix commit: 79890cf2

Round 04: FootDust.showCrater foot fields. showCrater guards table foot X, Y and Z field types before tonumber. Fault: A table or boolean X, Y or Z field on a table foot errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Fall and land hard; crater foot offset reads bad table fields as zero and never errors. Check in clips 8865 to 8868.
