# Map audit pass 19 round 19 (TEST ONLY)

- **Fault:** People.walkLoop trusts malformed waypoints and speed and writes a NaN CFrame after stalls.
- **Fix:** walkLoop requires two valid waypoints, finite positive speed fallback 5, and flatUnit guards replace flat.Unit.
- **Focused test:** test_map_pass19_round19: 2 tests OK.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
