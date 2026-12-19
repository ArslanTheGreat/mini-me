# Map audit pass 21 round 07 (TEST ONLY)

- **Fault:** Seam crack stages: `HG_OreDamage.stageOf` calls `tonumber` on the raw `DamageStage` attribute, which throws on a non-number attribute and stops the crack refresh.
- **Fix:** `HG_OreDamage.stageOf` now reads the attribute into `value`, calls `tonumber` only for number or string values and falls back to stage 0.
- **Focused test:** `test_map_pass21_round7` 1 test OK; proof `captures/map-audit-pass21/round-07/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
