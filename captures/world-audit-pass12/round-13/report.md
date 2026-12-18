# World audit pass 12 round 13 (TEST ONLY)

Fix commit: 5a14ec71

Round 13: AreaLight Light.start resets the light counter. Light.start reset hosts but never reset lights, so after a failed or repeated start the total lights printed was the running sum. The fix is: set lights = 0 before hosts = {} at the top of Light.start, in BETA and the map copy. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 12 check in Studio Play on TahaLaptop.
