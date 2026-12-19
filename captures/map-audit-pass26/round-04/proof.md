# Map audit pass 26 round 04 (TEST ONLY)

- **Fault:** SeamRush `SeamRush.start` indexes raw `cavern.TIERS`, so a non-table cavern argument errors the rush boot.
- **Fix:** `SeamRush.start` now takes `cavern.TIERS` only when both cavern and TIERS are tables.
- **Focused test:** `test_map_pass26_round4` failed first then 1 test OK; proof `captures/map-audit-pass26/round-04/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
