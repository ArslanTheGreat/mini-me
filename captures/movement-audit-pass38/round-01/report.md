# Movement audit pass 38 round 01 (TEST ONLY)

Fix commit: 79890cf2

Round 01: MovePose.roundProof scale. roundProof guards scale type before tonumber. Fault: A table or boolean scale errored inside tonumber or poisoned the factor. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; stride proof round factor stays 10 on bad scale and never errors. Check in clips 8865 to 8868.
