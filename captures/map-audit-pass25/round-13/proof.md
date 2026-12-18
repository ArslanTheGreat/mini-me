# Map audit pass 25 round 13 (TEST ONLY)

- **Fault:** Ore seams: `OreRevamp.respawn` writes fields on a non-table state and calls SetAttribute on a non-Instance node, so a bad respawn errors the node timer.
- **Fix:** `respawn` now returns for a non-table state or non-Instance node and calls the visible function only when present.
- **Focused test:** `test_map_pass25_round13` failed first then 1 test OK; proof `captures/map-audit-pass25/round-13/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
