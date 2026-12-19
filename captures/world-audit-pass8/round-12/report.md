# World audit pass 8 round 12 (TEST ONLY)

Fix commit: 4b45d0dd

Round 12: DayCycle preset, setHour and start accepted NaN or infinite hours and produced NaN hour and light values. Added finite fallbacks (0 in preset, 12 in setHour, 8.0 for start HOLD); light constants and palette unchanged. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Run the server at dawn and set the HOLD hour attribute to a number; the sky moves to that hour and no NaN appears in Output.
