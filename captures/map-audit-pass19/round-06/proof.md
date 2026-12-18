# Map audit pass 19 round 06 (TEST ONLY)

- **Fault:** DeepWellClient refusal refresh accepts a nil or non-table state reply.
- **Fix:** both refusal branches require okState and type(fresh) == table before applyState, else retryRefresh.
- **Focused test:** test_map_pass19_round6: 1 test OK (both copies).
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
