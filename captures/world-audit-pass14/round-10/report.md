# World audit pass 14 round 10 (TEST ONLY)

Fix commit: aafe5fdd

Round 10: TravelDoorsClient.bindCamera checks camera signal method. bindCamera called camera:GetPropertyChangedSignal without checking the method, erroring on a minimal camera. bindCamera now checks camera.GetPropertyChangedSignal before connecting ViewportSize, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 14 check in Studio Play on TahaLaptop.
