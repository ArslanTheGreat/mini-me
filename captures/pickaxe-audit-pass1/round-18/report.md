# Pickaxe audit pass 1 round 18 - MineLifeClient dedupes character watcher and ignores stale timer

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** MineLifeClient connected a fresh ch.ChildAdded handler on every watchTools() call and its delayed CharacterAdded timer could watch the old rig after a fast respawn. The watcher is now tracked once per character and stale timers return.
- **Fix:** applied in the source and proved by the focused test below.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass1_round18.py` (1 test method(s))
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass1_round18` plus focused older tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)

