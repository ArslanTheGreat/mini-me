# Map audit pass 23 round 18 (TEST ONLY)

- **Fault:** Ore break: `OreBreak.tumble` divides by raw `seconds`, so a zero, NaN or infinite value freezes or corrupts the slab tween.
- **Fix:** `OreBreak.tumble` now uses `stepSeconds` only when seconds is a finite positive number, else `TUMBLE`.
- **Focused test:** `test_map_pass23_round18` failed first then 1 test OK; proof `captures/map-audit-pass23/round-18/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
