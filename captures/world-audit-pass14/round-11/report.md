# World audit pass 14 round 11 (TEST ONLY)

Fix commit: aafe5fdd

Round 11: PhotoHelper.floorUnder sanitizes non-finite heights. floorUnder used raw fromY and fallbackY in the ray origin and fallback return, so a NaN or infinite height produced a broken camera point. floorUnder now coerces non-finite fromY to 0 and non-finite fallbackY to fromY before the raycast, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 14 check in Studio Play on TahaLaptop.
