# Map audit pass 21 round 17 (TEST ONLY)

- **Fault:** Rush HUD: `RushHud.secondsLeft` calls `tonumber(value)` before checking the type, so a boolean or table `Rush_Left` throws in the countdown draw.
- **Fix:** Both `RushHud` copies now require a number or string before `tonumber(value)` and return 0 otherwise.
- **Focused test:** `test_map_pass21_round17` 1 test OK; proof `captures/map-audit-pass21/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
