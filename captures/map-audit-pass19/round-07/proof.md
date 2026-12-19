# Map audit pass 19 round 07 (TEST ONLY)

- **Fault:** SeamFloor places the slab at NaN from a NaN or infinite FloorY attribute.
- **Fix:** FloorY is cleared when not a finite number; floorTop uses the attribute only when a number.
- **Focused test:** test_map_pass19_round7: 2 tests OK (map place guard kept).
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
