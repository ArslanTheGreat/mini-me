# World audit pass 13 round 07 (TEST ONLY)

Fix commit: d41a896c

Round 07: VillageReveal.bindCamera checks GetPropertyChangedSignal. bindCamera connected camera.ViewportSize without checking the camera had GetPropertyChangedSignal, erroring on a minimal camera object. bindCamera checks camera.GetPropertyChangedSignal is a function before connecting ViewportSize, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 13 check in Studio Play on TahaLaptop.
