# Movement audit pass 37 round 17 (TEST ONLY)

Fix commit: e3835f1c

Round 17: FootDust.step sanitizes stored state.protectUntil before the landing sound guard. Fault: A table, boolean, NaN or infinite stored state.protectUntil errored in compare. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Land and walk; stored sound protection time reads bad protectUntil as zero and never errors. Check in clips 8865 to 8868.
