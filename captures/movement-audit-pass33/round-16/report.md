# Movement audit pass 33 round 16 (TEST ONLY)

Fix commit: 897647f6

Round 16: FootDust.footAt requires a BasePart root before using the root Position fallback. Fault: footDust.footAt requires a BasePart root before using the root Position fallback. Fix: footDust.footAt requires a BasePart root before using the root Position fallback. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk, sprint and slide; foot dust still comes from the R6 legs and falls back safely. Check in clips 8865 to 8868.
