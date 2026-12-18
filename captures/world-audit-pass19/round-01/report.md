# World audit pass 19 round 01 (TEST ONLY)

Fix commit: 2117eba6b

Round 01: RusticFinish.cap validated pos, radius and s for NaN and radius/s for infinity but not infinite pos coordinates, so an infinite dome centre reached part placement. RusticFinish.cap also rejects infinite pos X, Y or Z before the dome bands. Test `scripts/test/test_world_pass19_round01.py` failed first on old source, then passed. BETA and the map copy are byte-identical. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 19 check in Studio Play on TahaLaptop.
