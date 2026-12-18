# Movement audit pass 25 round 18 (TEST ONLY)

Fix commit: f3c774bd

Round 18: FootDust.step now rejects or clears Health type before dead compare. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and land: steps and craters are unchanged; probe a string or NaN Health and FootDust stops cleanly with no error.
