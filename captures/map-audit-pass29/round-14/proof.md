# Map audit pass 29 round 14 (TEST ONLY)

- **Fault:** WorldPaint.modeOfAncestors walks Name on a non-Instance value, so a bad value errors the paint mode walk.
- **Fix:** `WorldPaint.modeOfAncestors` now returns built unless d is an Instance.
- **Focused test:** `test_map_pass29_round14` failed first then 1 test OK; proof `captures/map-audit-pass29/round-14/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared map modules are synced byte-identical across map and BETA copies.
