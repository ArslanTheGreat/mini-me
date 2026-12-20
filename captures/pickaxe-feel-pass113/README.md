# Pickaxe feel pass 113 parse audit captures (TEST ONLY)

- Tool: `scripts/test/luau_parse_audit.py` (parser `luau-analyze` 0.749 in `.tools`).
- Full audit log: `captures/pickaxe-feel-pass113/luau-parse-audit.log` (553 files: 548 CLEAN, 5 FAIL, 0 SKIP).
- Fail-first log: `logs/fail-first.txt` (`Ran 20 tests in 0.004s FAILED (failures=20)`).
- Tests log: `logs/tests.txt` (`Ran 20 tests in 0.504s OK`).
- Faults: beta `src/client/FootIK.luau:226`, beta `src/client/Locomotion.luau:50`, beta `src/client/PlayerMoves.luau:611`, map `Client/FootIK.luau:226`, map `Client/Locomotion.luau:50`. All movement files; reported only, not edited.
- No false alarms from data-table or Studio-only classes; skip rule in tool (`--!data-table`, `--!studio-only`).
- Docs only plus audit tool and tests. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. No player source, protected file, card art, Gemkin data or ladder changed. Count mirror 11158 after fresh origin merge (card 77 and NPC 66); close-out commit 63f25d8c8.
