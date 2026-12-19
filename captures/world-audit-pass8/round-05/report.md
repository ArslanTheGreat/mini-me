# World audit pass 8 round 05 (TEST ONLY)

Fix commit: 11c001c9

Round 05: GearPanel's FIT, EQUIP BEST and TAKE ALL OFF handlers read fresh.line whenever InvokeServer succeeded, so a nil or non-table reply errored. Guarded all three replies with type(fresh) == "table" before applyState and the line read. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Open a girl card, tap GEAR and press FIT, EQUIP BEST and TAKE ALL OFF; the status line updates and no Output error appears when a reply is missing.
