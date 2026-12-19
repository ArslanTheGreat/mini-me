# Map audit pass 19 round 08 (TEST ONLY)

- **Fault:** SeamRush giveHeavyCore accepts infinite WalkSpeed and slows forever.
- **Fix:** base WalkSpeed is checked finite and positive with fallback 18 before the slow is applied.
- **Focused test:** test_map_pass19_round8: 2 tests OK.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
