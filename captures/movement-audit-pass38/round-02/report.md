# Movement audit pass 38 round 02 (TEST ONLY)

Fix commit: 79890cf2

Round 02: FootDust.canStep speed. canStep guards speed type before tonumber. Fault: A table or boolean speed errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint; step gate reads bad speed as zero and never errors. Check in clips 8865 to 8868.
