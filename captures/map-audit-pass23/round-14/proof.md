# Map audit pass 23 round 14 (TEST ONLY)

- **Fault:** Ore team join: `OreRevamp.join` treats a non-table profile or non-table idle/team as valid, then sets `p.idle.copies` and errors.
- **Fix:** `OreRevamp.join` now returns for a non-table profile or not-ready player, and creates table `p.idle`, `p.team` and `p.idle.copies` when needed.
- **Focused test:** `test_map_pass23_round14` failed first then 1 test OK; proof `captures/map-audit-pass23/round-14/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
