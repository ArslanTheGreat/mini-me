# Movement audit pass 47 round 06 (TEST ONLY)

Fix commit: 04f0bf703

Round 06: FootDust.updateChunks - FootDust.updateChunks integrates age, velocity and spin by dt with no guard; a direct non-number, NaN, negative or infinite dt corrupts every active chunk arc. FootDust.updateChunks now sanitizes dt through numeric-string conversion and resets non-number, non-finite or negative dt to 0 before the chunk loop. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
