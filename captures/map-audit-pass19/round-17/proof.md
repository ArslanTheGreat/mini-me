# Map audit pass 19 round 17 (TEST ONLY)

- **Fault:** FallSave treats an infinite or future HG_DeepGateAt as a fresh gate every frame.
- **Fix:** byGate now also requires gateAt <= now within 2 s and finite.
- **Focused test:** test_map_pass19_round17: 2 tests OK (both copies).
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
