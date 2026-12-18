# Movement audit pass 47 round 03 (TEST ONLY)

Fix commit: 04f0bf703

Round 03: FootDust.puff - FootDust.puff guards the puff position but passes count straight into math.floor; a table, boolean, NaN or infinite count errors or emits nothing sane. FootDust.puff now sanitizes count to a finite number with fallback 1 before emitter:Emit rounds it. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
