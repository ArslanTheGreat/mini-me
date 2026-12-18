# Map audit pass 19 round 09 (TEST ONLY)

- **Fault:** CuttingHouse.rateFor errors on a non-table core or bad tier.
- **Fix:** rateFor returns nil for a non-table core and floors a finite raw tier with fallback 1.
- **Focused test:** test_map_pass19_round9: 2 tests OK.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
