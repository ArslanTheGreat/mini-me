# Map audit pass 19 round 20 (TEST ONLY)

- **Fault:** Save retry success clears a newer pending snapshot and leaves the retry badge on.
- **Fix:** retryPending updates a newer pending expected revision, updates the session expected/profile revision, clears HG_SaveState only when nothing else is pending; worker and map copy match.
- **Focused test:** test_map_pass19_round20: 2 tests OK.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
