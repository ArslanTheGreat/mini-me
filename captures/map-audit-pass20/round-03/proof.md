# Map audit pass 20 round 03 (TEST ONLY)

- **Fault:** Lost Meridian return pad kept the 3 s cooldown after a failed `TeleportAsync` and restored its prompt text without checking the prompt still existed.
- **Fix:** `HG_ReturnToTown` now clears `last[player]` on failure and guards the delayed label restore with `if prompt.Parent then`.
- **Focused test:** test_map_pass20_round3: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
