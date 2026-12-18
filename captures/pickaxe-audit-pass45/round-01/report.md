# Pickaxe Audit Pass 45 Round 01

STATUS: TEST ONLY - Studio Play is not reachable from this cloud chat; no fake Play claim
TEST: scripts/test/test_pickaxe_pass45_round01.py
COMMIT: a8bade52

Round 1: PickaxeJuice.linger refuses a non-table CONFIG.

Fault: linger indexed PickaxeJuice.CONFIG[name] on a non-table CONFIG, so a corrupted
CONFIG table errored before the timer fallback.

Fix: linger checks type(PickaxeJuice.CONFIG) == "table" after the name guard and returns
the fallback when it is not.

New: pass 43 round 14 guarded a non-table tiers list and round 17 guarded on(); linger
still indexed a non-table CONFIG.

$ python3 -m unittest scripts.test.test_pickaxe_pass45_round01  # before fix
FAILED (failures=1) exit 1 (expected fail on pre-fix source)

$ python3 -m unittest scripts.test.test_pickaxe_pass45_round01  # after fix
Ran 1 test
OK exit 0

$ cmp projects/hidden-gems-beta/src/shared/PickaxeJuice.luau projects/hidden-gems/Shared/PickaxeJuice.luau
identical

Swing stays The Forge style: stat-driven hit by power vs ore need, one hit at the contact
frame in range, pick head position is visual only; no swing pose values changed; R6 C0
only, no RightShoulder.Transform, no R15. 0 Studio Play frames, no save, no publish.
