# Map audit pass 19 round 04 (TEST ONLY)

- **Fault:** DeepWell.addDust pays a Shard for negative and zero amounts.
- **Fix:** addDust refuses non-finite and amount <= 0 after the finite guard and returns the balance.
- **Focused test:** test_map_pass19_round4: 2 tests OK (headless skipped on this VM, no luau binary).
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
