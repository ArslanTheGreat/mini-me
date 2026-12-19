# Map audit pass 19 round 14 (TEST ONLY)

- **Fault:** PhysicalMining accepts an infinite Hits attribute so a seam never breaks.
- **Fix:** Hits floors before the finite check and falls back to 4 at infinity.
- **Focused test:** test_map_pass19_round14: 2 tests OK.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
