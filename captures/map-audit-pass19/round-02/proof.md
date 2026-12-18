# Map audit pass 19 round 02 (TEST ONLY)

- **Fault:** DeepWell load keeps NaN, infinite, negative and fractional saved numbers.
- **Fix:** safeWhole helper floors and caps dust, pity, pulls and refundOwed after the saved reads.
- **Focused test:** test_map_pass19_round2: 2 tests OK (map copy matches).
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
