# Map audit pass 19 round 01 (TEST ONLY)

- **Fault:** Door retries restart at 2 and never reach the five-attempt cap.
- **Fix:** TravelDoors async TeleportInitFailed now counts tries per player, caps at Cfg.attempts, clears tries on finish and leave.
- **Focused test:** test_map_pass19_round1: 3 tests, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting, save, publish and Boofy's read-only files were not touched. Map copies are synced for this round where the test requires byte parity.
