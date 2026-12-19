# World audit pass 10 round 18 (TEST ONLY)

Fix commit: 2a5d1874

Round 18: MoodLight.words rejects a non-string name. `MoodLight.words` uses `""` unless `type(name) == "string"` before the camel-case split, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 10 check in Studio Play on TahaLaptop.
