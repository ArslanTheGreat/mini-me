# Pickaxe feel pass 61 repo-side proof (TEST ONLY)

- Base check first (known-good v794-base carry build + pre-feel movement): `test_pickaxe_feel_pass61_base.py` Ran 3 tests OK; focused movement `test_move_pose`, `test_move_stride`, `test_move_pose_runner`, `test_locomotion_owner` Ran 62 tests OK.
- Failing-first before patch: 12 pass 61 round tests Ran 12 tests FAILED (failures=12).
- After fix: `test_pickaxe_feel_pass61_*.py` Ran 15 tests OK.
- Focused pickaxe suite: Ran 1551 tests OK (skipped=211).
- BETA/map copies of `PickaxeCarry.luau`, `PickaxeJuice.luau`, `PickaxeJuiceClient.luau` byte-identical with `cmp`.
- Proof frames: `frames/r01-idle-tilt/frame.svg` .. `frames/r12-break-shade-drop/frame.svg`, each folder with `note.md` (what to look for + looks right / off), plus `NOTES.md`; look check `look-check.svg` + `LOOK-CHECK.md`.
- 0 Studio Play frames; no save, no publish. Play checklist owed on TahaLaptop.
