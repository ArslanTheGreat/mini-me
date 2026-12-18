# Map audit pass 24 round 05 (TEST ONLY)

- **Fault:** Guide panel: `Guide.giveStarter` writes profile tables through `or {}` without table checks, so a corrupt profile errors the free first girl.
- **Fix:** `Guide.giveStarter` now waits and retries for a non-table profile, and checks inventory, gemkin, cards, met and party are tables before writing.
- **Focused test:** `test_map_pass24_round5` failed first then 1 test OK; proof `captures/map-audit-pass24/round-05/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
