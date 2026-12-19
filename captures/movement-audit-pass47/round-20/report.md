# Movement audit pass 47 round 20 (TEST ONLY)

Fix commit: 2684b3dd0

Round 20: MoveClip.upgradePose - MoveClip.upgradePose indexes UPGRADE_NUMBERS with name before checking its type; a table or number name errors or returns nil for an otherwise valid walk pose. MoveClip.upgradePose now falls back to the walk clip when name is not a string before the UPGRADE_NUMBERS lookup. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
