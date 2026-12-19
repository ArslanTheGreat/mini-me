# World audit pass 15 round 01 (TEST ONLY)

Fix commit: e5e2f3d0

Round 01: DayCycle.start heartbeat HOLD attribute type. The heartbeat passed the raw HG_HoldHour workspace attribute to tonumber, so a table or boolean attribute errored every tick instead of ignoring the hold. The heartbeat reads the raw attribute, rejects a non-number and non-string value as nil, then calls tonumber in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 15 check in Studio Play on TahaLaptop.
