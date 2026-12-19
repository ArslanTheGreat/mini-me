# World audit pass 13 round 20 (TEST ONLY)

Fix commit: cb7d0a4a

Round 20: AreaLight Light.check skips invalid hosts. Light.check processed non-Instance or destroyed host entries and errored calling methods on them. Light.check skips entries whose host is not an Instance or whose Parent is nil before reading lights, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 13 check in Studio Play on TahaLaptop.
