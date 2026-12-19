# Movement audit pass 32 round 13 (TEST ONLY)

Fix commit: 7ae3ac3a

Round 13: FootIK.targetFor - FootIK.targetFor sanitizes table foot components with tonumber. Fault: A table foot with a string X field reached math.abs and errored. Fix: targetFor converts fx, fy and fz with tonumber before the finite check. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Walk on stairs; a table foot probe with a bad X reads zero. Check planted feet and stride in clips 8865 to 8868.
