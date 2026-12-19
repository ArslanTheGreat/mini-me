# Map audit pass 29 round 20 (TEST ONLY)

- **Fault:** GemkinMine.stats indexes raw Roster.byId with a non-string id, so a bad id or roster errors her stat lookup.
- **Fix:** `GemkinMine.stats` now returns nil unless Roster and Roster.byId are tables and id is a string.
- **Focused test:** `test_map_pass29_round20` failed first then 1 test OK; proof `captures/map-audit-pass29/round-20/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
