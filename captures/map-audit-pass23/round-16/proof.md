# Map audit pass 23 round 16 (TEST ONLY)

- **Fault:** Ore idle heartbeat: `OreRevamp.tickTeam` reads raw `p.idle`, `idle.copies` and `p.team`, so a bad profile errors the idle ore tick.
- **Fix:** `OreRevamp.tickTeam` now guards profile, idle, copies and team tables and skips non-table team workers.
- **Focused test:** `test_map_pass23_round16` failed first then 1 test OK; proof `captures/map-audit-pass23/round-16/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
