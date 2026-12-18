# Movement audit pass 37 round 15 (TEST ONLY)

Fix commit: e3835f1c

Round 15: FootDust.showCrater sanitizes stored state.spawnedAt before the respawn skip compare. Fault: A table, boolean, NaN or infinite stored state.spawnedAt errored in subtraction. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Land hard; crater respawn skip reads bad spawnedAt as zero and never errors. Check in clips 8865 to 8868.
