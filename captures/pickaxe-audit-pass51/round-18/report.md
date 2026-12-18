# Pickaxe audit pass 51 round 18 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** ToolUse.setFor refuses a non-number token map value

**Fault:** ToolUse.setFor computed the next token as (byName[name] or 0) + 1 without checking the stored token was a number, so a malformed token map value errored the attribute set.

**Fix:** ToolUse.setFor now reads the stored token, resets a non-number or non-finite value to 0, and increments that value.

**New vs earlier passes:** Fresh pass 51 guard; pass 44 round 13 guarded the per-player token map table, but the stored token value was added raw.

**Pass note:** Pass 51 was claimed as free on newest main `d03493f6b` after pass 50 closed at `8e3cce97e`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass51_round18.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.007s FAILED (failures=20)`) and passed after the fix. Fix commit `de4b9fdb2`. BETA source `projects/hidden-gems-beta/src/server/ToolUse.luau` and map copy `projects/hidden-gems/Server/ToolUse.luau` are byte-identical with cmp. Focused pass 51: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1365 tests in 0.915s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
