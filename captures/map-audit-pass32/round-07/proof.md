# Map audit pass 32 round 07 (TEST ONLY)

- **Fault:** Inventory.give trusts a bad player, item id or count, so bad input errors the grant or writes a NaN count.
- **Fix:** `Inventory.give` now returns false, Bad request unless player is an Instance and itemId is a string, and normalises a bad or negative count to 1 and floors it before the item check.
- **Focused test:** `test_map_pass32_round7` failed first then 1 test OK; proof `captures/map-audit-pass32/round-07/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Shared modules keep map and BETA copies byte-identical.
