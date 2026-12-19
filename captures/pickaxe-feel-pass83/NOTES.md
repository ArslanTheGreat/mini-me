# Pickaxe Feel Pass 83 proof notes (TEST ONLY)

- Goal: phoneNow detection against real viewport sizes, Carry/Juice agreement mid-swing, phone layout values on desktop too, HG_PickCarryPhone lifecycle, touch drag memory, and viewport rotation mid-swing and mid-carry.
- Fix commit: `a4418d2c5`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). BETA and map copies of `PickaxeCarry.luau` (162475 B, sha256 `e0e403c4e56705da`) and `PickaxeJuiceClient.luau` (193593 B, sha256 `3d7097453761d50a`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.027s FAILED (failures=15, errors=5)` (all 20 rounds failed or errored first).
- After fix: `Ran 20 tests in 0.024s OK`; focused pickaxe `Ran 1981 tests in 1.675s OK (skipped=227)`; movement with base `Ran 65 tests in 0.279s OK`.
- Count mirror 9149 on the pre-merge tree; final merged tree count is 9149 if origin kept the same tree, recorded in the pass doc and handoff after merge.
- Stale pass 82 tests refreshed for the stricter touch-only threshold (`round02`, `round03`, `round09`, `round10` and `captures/pickaxe-feel-pass82/gen_tests.py`): a non-touch small window is no longer a phone.
- 24 source SVG mockups with `frame.svg` and `note.md` each, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play.
