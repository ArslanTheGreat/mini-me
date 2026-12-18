# Movement audit pass 47 round 01 (TEST ONLY)

Fix commit: 04f0bf703

Round 01: FootDust.num - FootDust.num passes min and max straight to NumberRange.new; a non-number, NaN or infinite endpoint errors or builds a corrupt emitter size. FootDust.num now sanitizes min and max through numeric-string conversion and finite fallbacks, swaps an inverted range, then calls NumberRange.new. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
