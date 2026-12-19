# Map audit pass 22 round 19 (TEST ONLY)

- **Fault:** Hollow Lanterns detail: `HG_Hollow_Sway` tweens any model child named `SwayRoot` as a BasePart and keeps a `while true` loop after the root is destroyed.
- **Fix:** `HG_Hollow_Sway` now requires `root:IsA("BasePart")` and loops `while root.Parent do`, breaking after the wait if the root is gone.
- **Focused test:** `test_map_pass22_round19` failed first then 1 test OK; proof `captures/map-audit-pass22/round-19/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
