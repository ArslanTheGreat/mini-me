# Map audit pass 32 round 03 (TEST ONLY)

- **Fault:** Inventory.def indexes raw Equipment.items with a non-string item id, so a bad id errors the item lookup.
- **Fix:** `Inventory.def` now returns nil unless itemId is a string before indexing Equipment.items.
- **Focused test:** `test_map_pass32_round3` failed first then 1 test OK; proof `captures/map-audit-pass32/round-03/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
