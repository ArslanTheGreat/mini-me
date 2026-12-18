# Map audit pass 19 round 11 (TEST ONLY)

- **Fault:** GirlCompanions refresh can throw and Changed accepts non-table state.
- **Fix:** refresh uses pcall, requires table state and tables for girls and party; redraw is reused; party key keeps strings.
- **Focused test:** test_map_pass19_round11: 3 tests OK.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
