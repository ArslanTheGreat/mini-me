# Pickaxe audit pass 10 round 9 - PhysicalMining.strike rejects infinite aim before Unit

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** An infinite aim vector passed the finite NaN guard because its Magnitude is infinite, so aim.Unit produced NaN components.
- **Fix:** strike now replaces any aim with a positive or negative infinite component with forward before aim.Unit.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass10_round09.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass10_round09` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
