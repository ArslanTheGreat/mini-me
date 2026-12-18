# Movement audit pass 37 round 18 (TEST ONLY)

Fix commit: 54acff1a

Round 18: Landing.landed guards HG_DawnUntil attribute type before tonumber. Fault: A table or boolean HG_DawnUntil attribute errored inside tonumber. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Fall with Dawn Hold active; landed reads a bad HG_DawnUntil attribute as zero and never errors. Check in clips 8865 to 8868.
