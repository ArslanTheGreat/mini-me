# World audit pass 10 round 02 (TEST ONLY)

Fix commit: 48dcd5d8

Round 02: GearPanel status line floors fractional girl stats. Added `healthInt`, `chargeInt` and `dustInt` with `math.floor` before the status format line, in BETA and the map copy; both copies byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: run the focused world pass 10 check in Studio Play on TahaLaptop.
