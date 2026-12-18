# Map audit pass 25 round 12 (TEST ONLY)

- **Fault:** Ore seams: `OreRevamp.setBar` passes a raw fraction to math.clamp and calls Cancel on any barTween, so a bad fraction or tween errors the bar update.
- **Fix:** `setBar` now guards the state table, uses a finite number fraction else 1, and cancels only an Instance tween.
- **Focused test:** `test_map_pass25_round12` failed first then 1 test OK; proof `captures/map-audit-pass25/round-12/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
