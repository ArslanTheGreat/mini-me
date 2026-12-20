# Pickaxe Feel Pass 104 notes (TEST ONLY)

Fix commit `5ffee2340`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish. R6 only, C0 only.

- Target 1: report only in `docs/PICKAXE-FEEL-PASS104.md`; all five owned GLBs are Y-long, protected `size.X` gives in-hand C1 0.09630 to 0.09928 for all eight tiers; correct longest-axis value is 1.26489 (0.38511 from butt, 11.67%). No protected edit.
- Target 2: report only; exact rows wood 0/0, stone 250/20, copper 650/45, iron 1600/100, gold 3800/220, crystal 9000/500, obsidian 21000/1200, uranium 48000/3000 with keys `shards` and `exp`; Stone is 250 Shards plus 20 exp, not Glimmer.
- Target 3: proof only; X-long test mesh 3.3 x 0.18 x 0.18 and Y-long starter tier both stow at 1.26489 with fraction 0.3833.
- Target 4: local Carry adds `TIER_MISSING_REPORT`, `meshTemplatePresent` and `reportMissingTier` with once-per-tier reporting in attach, noteTierChange and step; visible part fallback stays, no error, no invisible pickaxe. Local Juice adds marker and ready print only, no `MeshPart` word.
- Checks: fail-first 20 failures; after fix 20 OK; focused pickaxe 2401 tests 195 failures 56 errors skipped 227 (2381 baseline + 20, same baseline 251 failures+errors, 0 new); pass 95-98 80 tests 20 failures all outside-lane PhysicalMining parity; parser 3 skipped; full count 10475.
- 20 source SVG mockups under `frames/`, `LOOK-CHECK.md`, `logs/`, `fix.patch`. Source mockups, not live Studio Play.
