# Movement audit pass 46 round 15 (TEST ONLY)

Fix commit: 24fb516fd

Round 15: MoveClip.warpPhase - MoveClip.warpPhase sends a numeric-string phase to 0; it now converts string p with tonumber before the finite check while keeping the huge-phase reduction. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
