# Map audit pass 20 round 14 (TEST ONLY)

- **Fault:** `SeamWalk` trusted non-finite body positions, step vectors, home, range and seam coordinates, which could turn a refused step into a NaN move.
- **Fix:** Added finite guards in `clearance`, `next` and `pullOut` that hold a bad body at 0,0 or at its current position and ignore non-finite seams; both copies match.
- **Focused test:** test_map_pass20_round14: 1 test, 0 fail, 0 skip.
- **Real Studio Play frame:** OWED on TahaLaptop Studio; 0 real Play frames in this cloud chat. This file is a source/test proof, not a Play frame.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, movement and pickaxe files were not touched. Map copies are synced where shared.
