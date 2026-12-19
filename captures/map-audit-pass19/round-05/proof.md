# Map audit pass 19 round 05 (TEST ONLY)

- **Fault:** DeepWellClient applyState shows raw dust, pity and collection values.
- **Fix:** safeWhole sanitizes cost, pity, pulls, dust and collection; HUD labels and stored state use clean numbers.
- **Focused test:** test_map_pass19_round5: 1 test OK (both copies).
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
