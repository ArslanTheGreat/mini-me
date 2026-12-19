# Map audit pass 23 round 08 (TEST ONLY)

- **Fault:** Gemkin mining stats: `GemkinMine.bonus` reads `ctx.quiet` and `ctx.swing` raw and divides by raw `G.qualityMax`/`G.percentDivisor`, so a bad ctx or config errors a swing.
- **Fix:** `GemkinMine.bonus` now rejects a non-table ctx, defaults quality max to 20 and percent divisor to 100, checks `ctx.swing` is a finite number and guards ability quality and percent values.
- **Focused test:** `test_map_pass23_round8` failed first then 1 test OK; proof `captures/map-audit-pass23/round-08/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
