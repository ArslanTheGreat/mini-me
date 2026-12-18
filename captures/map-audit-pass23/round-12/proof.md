# Map audit pass 23 round 12 (TEST ONLY)

- **Fault:** Ore seam reward: `OreRevamp.payRoll` writes `p.cards` and `p.cards.met` after a copy roll without checking the profile, so a nil or bad profile errors the reward path.
- **Fix:** `OreRevamp.payRoll` now updates `p.cards` and `p.cards.met` inside `if type(p) == "table" then` and only uses table cards/met.
- **Focused test:** `test_map_pass23_round12` failed first then 1 test OK; proof `captures/map-audit-pass23/round-12/proof.md`. Studio Play owed.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement and pickaxe files were not touched. Map copies are synced where shared.
