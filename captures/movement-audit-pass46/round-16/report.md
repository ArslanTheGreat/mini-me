# Movement audit pass 46 round 16 (TEST ONLY)

Fix commit: 70cc25629

Round 16: SprintWind.pointOffset - SprintWind.pointOffset passes raw ring.height/front/side/back to Vector3.new; it now sanitizes each field through ringNumber (numeric-string accepted, non-number/non-finite becomes 0) before Vector3.new. Test failed first on old source, then passed after the fix. BETA and map copy byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: check lean into turn, knee lift, stride, planted feet and reversal in clips 8865 to 8868.
