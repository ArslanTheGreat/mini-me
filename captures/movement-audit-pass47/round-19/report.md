# Movement audit pass 47 round 19 (TEST ONLY)

Fix commit: 2684b3dd0

Round 19: MoveClip.swingAt - MoveClip.swingAt rejects every non-number phase, so a numeric string from an attribute or command is treated as rest instead of phase 0.25. MoveClip.swingAt now converts a string phase with tonumber before the existing finite guard. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
