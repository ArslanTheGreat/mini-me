# Map audit pass 19 round 16 (TEST ONLY)

- **Fault:** Claim.restorePlots trusts malformed saved owner, name and timestamp.
- **Fix:** restore validates a positive integer owner, string name fallback Miner and a finite clamped lastSeen.
- **Focused test:** test_map_pass19_round16: 1 test OK.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
