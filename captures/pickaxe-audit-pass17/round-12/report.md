# Pickaxe audit pass 17 round 12 - PhysicalMining.strike refuses a body welded to a SeatPart

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PhysicalMining.strike checked Humanoid.Sit and PlatformStand but not a non-nil Humanoid.SeatPart, so a seated body whose Sit flag had not flipped yet could cut a seam or ore node on the server.
- **Fix:** strike now refuses a non-nil SeatPart with the same seated or ragdolled refusal right after the Sit and PlatformStand check.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round12.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round12` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 535 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
