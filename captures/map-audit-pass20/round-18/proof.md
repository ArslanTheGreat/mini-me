# Map audit pass 20 round 18 (TEST ONLY)

- **Fault:** `GemkinPanel.fitPanel` clamped only height and kept the fixed 296 px width on a narrower phone, so the panel could extend past the screen edge.
- **Fix:** `fitPanel` now reads finite viewport width and clamps panel width to `math.min(PANEL_W, math.max(240, vw - 24))` while keeping the height clamp; both copies match.
- **Focused test:** test_map_pass20_round18: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
