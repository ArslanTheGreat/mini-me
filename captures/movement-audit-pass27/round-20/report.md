# Movement audit pass 27 round 20 (TEST ONLY)

Fix commit: f916c018

Round 20: FootDust.step sanitizes corrupted gait phase. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk and sprint across dirt: footstep dust still fires on the contact frames; probe a NaN, infinity or string phase and the next phase is finite.
