# NPC audit pass 66 captures (TEST ONLY)

- Fresh origin fetch before start: origin unchanged at `9632a7172`; fix/tests `bc279ee0f`.
- Fresh origin fetch before push: `259470e5d` (pickaxe 112, map 68) merged in `d3eb74236`, then final origin `448b3c380` (card 77) merged keeping both sides; final count mirror `11138`.
- Fail-first on clean pre-fix worktree: 20 of 20 rounds FAILED (`Ran 20 tests FAILED (failures=20)`).
- Focused pass 66: `Ran 20 tests OK`; pass 63/64/65: `Ran 60 tests OK`; all NPC suite: `Ran 1327 tests OK (skipped=172)`.
- BETA/map byte-identical: TalkBox and DeepWellClient. GuidanceHud and HudLayout untouched; 26 hashes for 13 read-only names match live.
- Target 3 already correct after pass 65, checked with model and read-only GuidanceHud source pins.
- 20 rounds under `round-01..20/`, each with `report.md`, `evidence.json`, `checks.log`.
- TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.
