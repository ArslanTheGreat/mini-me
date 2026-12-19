# World audit pass 13 round 11 (TEST ONLY)

Fix commit: 6497ffc2

Round 11: TravelDoorsClient.showLine guards text type. showLine passed text straight to a text label, so a nil or non-string prompt text errored instead of showing the fallback. showLine uses FALLBACK unless type(text) == "string", in BETA and both map copies; the Client/Top map variant keeps its own branch plus the same guard. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 13 check in Studio Play on TahaLaptop.
