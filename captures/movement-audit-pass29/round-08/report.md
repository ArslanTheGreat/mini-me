# Movement audit pass 29 round 08 (TEST ONLY)

Fix commit: 9cf327e7

Round 08: step normalizes dt with tonumber and resets non-finite or negative dt to 0 before the sprint or refill branch. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Sprint to empty over 8 s: a bad dt frame does not empty the bar in one frame. Check sprint lean and stride in clips 8865 to 8868.
