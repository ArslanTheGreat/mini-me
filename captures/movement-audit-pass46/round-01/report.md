# Movement audit pass 46 round 01 (TEST ONLY)

Fix commit: 3f81dbfd9

Round 01: Parkour.step - Parkour.step treats a truthy non-boolean input.boost as boost; it now resets non-boolean boost to false before boost drain. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
