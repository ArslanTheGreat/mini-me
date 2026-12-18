# Map audit pass 24 round 02 (TEST ONLY)

- **Fault:** Guide panel: `Guide.ownedOf` loops raw `p.inventory or {}` and calls for a non-table profile, so a corrupt profile errors the guide state.
- **Fix:** `ownedOf` now returns an empty set for a non-table profile and loops a table `inventory` only.
- **Focused test:** `test_map_pass24_round2` failed first then 1 test OK; proof `captures/map-audit-pass24/round-02/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
