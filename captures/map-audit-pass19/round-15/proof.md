# Map audit pass 19 round 15 (TEST ONLY)

- **Fault:** PhysicalMining accepts an infinite MineStr attribute and breaks on the next hit.
- **Fix:** MineStr floors before the finite check and resets to 0 at infinity.
- **Focused test:** test_map_pass19_round15: 2 tests OK.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
