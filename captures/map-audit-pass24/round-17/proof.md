# Map audit pass 24 round 17 (TEST ONLY)

- **Fault:** Ore seams: `OreRevamp.seamHealthOf` reads raw `E.oreHealth` and `E.qualitySeams`, so a missing config or non-number seam count errors the ore reset.
- **Fix:** `seamHealthOf` now checks both config tables, uses a finite positive pool else 120, and a finite seam count with minimum 1.
- **Focused test:** `test_map_pass24_round17` failed first then 1 test OK; proof `captures/map-audit-pass24/round-17/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
