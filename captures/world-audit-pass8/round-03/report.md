# World audit pass 8 round 03 (TEST ONLY)

Fix commit: aea950e1

Round 03: QualityClient setLow referenced ROW and paintRow that were declared later, so the closure read globals and pressing G while the settings panel was open did not repaint the QUALITY/HIGH/LOW row. Declared both locals before setLow and assigned paintRow later. BETA and map copy byte-identical. Test failed first on old source, then passed. TEST ONLY, 0 Studio Play frames, no save, no publish.

Play check: Open SETTINGS, press G and see the row switch HIGH/LOW and colour.
