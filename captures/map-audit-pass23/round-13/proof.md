# Map audit pass 23 round 13 (TEST ONLY)

- **Fault:** Ore team: `OreRevamp.grade` indexes `p.cards.met[id]` without checking tables, so a corrupt profile errors team assign and tickTeam.
- **Fix:** `OreRevamp.grade` now requires table `p`, `p.cards` and `p.cards.met` before the met lookup.
- **Focused test:** `test_map_pass23_round13` failed first then 1 test OK; proof `captures/map-audit-pass23/round-13/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
