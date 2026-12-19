# Map audit pass 24 round 01 (TEST ONLY)

- **Fault:** Guide panel: `Guide.unlocked` reads `p.guide` on a non-table profile, so a corrupt profile errors the guidebook page list.
- **Fix:** `unlocked` now returns false when `p` is not a table before reading `p.guide`.
- **Focused test:** `test_map_pass24_round1` failed first then 1 test OK; proof `captures/map-audit-pass24/round-01/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
