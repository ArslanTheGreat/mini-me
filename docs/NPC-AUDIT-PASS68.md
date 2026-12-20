# NPC audit pass 68 - TEST ONLY

Base after fresh origin fetch before start: origin unchanged at `1eeb1d148`; fix/tests: `e59efb7ec`.
Fresh origin before push: `42362e9e3` (card audit pass 79; pickaxe 114 and map 70 not present in the fetched origin) merged keeping both sides in `2b6e0a2ef`; final count mirror `11258`.
Mode: TEST ONLY, 0 Studio Play frames, no Studio writes, no save and no publish.

## Cause in two plain lines for Arslan

Pass 66 added two new connections in DeepWellClient that assumed ProximityPromptService and UserInputService were always there.
The old Pass 4-9 test mocks return empty tables for those services, so the client indexed nil with Connect and crashed; Pass 68 checks every connection through one safe helper.

## Scope (three targets)

1. **Pass 66 nil Connect fixed; 13 old Pass 4-9 tests green again.** `DeepWellClient.luau` adds `safeConnect`, which checks the owner, signal and callback before calling `Connect`. All external signals now go through it: `ProximityPromptService.PromptShown` (Deep Well and other prompt handlers), `PromptHidden`, `UserInputService.InputEnded`, `WindowFocusReleased`, `RunService.Heartbeat`, player and playerGui attribute signals, GearOpen, Ready, Open remote, prompt ancestry/enabled and camera/workspace property signals. The 13 old Pass 4-9 tests that failed with `attempt to index nil with 'Connect'` pass again without test changes. Pass 66/67 source pin lines stay present for their regression tests.
2. **Same nil pattern safe and quiet across the DeepWellClient path.** `safeConnect` is keyed so a second connect for the same key returns the existing connection and does not duplicate callbacks. Missing signals are stored as pending requests and retried from one Heartbeat connection; no `task.delay` or `task.spawn` side effect shifts old test timers. A late-joining GearOpen or Ready object connects when it appears. `playerStillHere()` checks `IsDescendantOf(Players)` (with LocalPlayer fallback for old mocks); if the player leaves mid-connect, `cleanupConnections()` disconnects every connection, clears pending requests and stops callbacks with no error or print. All connection work is inside `pcall`.
3. **One regression test per fixed nil and plain cause note.** Every fixed nil has a named pass 68 regression test and a key in `FIXED_NIL_KEYS`: prompt shown/hidden, input ended/window focus, heartbeat retry/refresh, player and GUI attributes, GearOpen, Ready, open remote, prompt child signals and camera/workspace. The two-line plain cause note for Arslan is above.

## Rounds (20, fail-first)

| round | area | fix | proof |
| --- | --- | --- | --- |
| 01 | Target 1 old 13 Pass 4-9 tests | `safeConnect` helper present; all 13 old Luau tests pass again. | `captures/npc-audit-pass68/round-01/` TEST ONLY |
| 02 | Target 1 PromptShown nil service | PromptShown handlers use `safeConnect`; missing service is safe and quiet. | `captures/npc-audit-pass68/round-02/` TEST ONLY |
| 03 | Target 1 PromptHidden nil service | PromptHidden uses `safeConnect`; missing service is safe and quiet. | `captures/npc-audit-pass68/round-03/` TEST ONLY |
| 04 | Target 1 InputEnded nil service | InputEnded uses `safeConnect`; missing service is safe and quiet. | `captures/npc-audit-pass68/round-04/` TEST ONLY |
| 05 | Target 1 WindowFocusReleased nil service | WindowFocusReleased uses `safeConnect`; missing service is safe and quiet. | `captures/npc-audit-pass68/round-05/` TEST ONLY |
| 06 | Target 1 RunService Heartbeat nil service | Heartbeat retry and refresh use `safeConnect`; missing service is safe and quiet. | `captures/npc-audit-pass68/round-06/` TEST ONLY |
| 07 | Target 1 player attribute method nil | DW_Shards and BETA_TravelNote use `safeConnect`; missing method is safe and quiet. | `captures/npc-audit-pass68/round-07/` TEST ONLY |
| 08 | Target 1 playerGui attribute method nil | EdgeMenu and HG_RevealCardOpen use `safeConnect`; missing method is safe and quiet. | `captures/npc-audit-pass68/round-08/` TEST ONLY |
| 09 | Target 1 GearOpen nil | GearOpen uses a late getter through `safeConnect`; no raw nil `Connect`. | `captures/npc-audit-pass68/round-09/` TEST ONLY |
| 10 | Target 1 Ready event nil | Ready event uses a late getter through `safeConnect`; no raw nil `Connect`. | `captures/npc-audit-pass68/round-10/` TEST ONLY |
| 11 | Target 1 Open remote and prompt child signals | Open remote, prompt ancestry and Enabled use `safeConnect`; no raw nil `Connect`. | `captures/npc-audit-pass68/round-11/` TEST ONLY |
| 12 | Target 1 camera and workspace property signals | CurrentCamera and ViewportSize use `safeConnect`; old camera pin lines kept. | `captures/npc-audit-pass68/round-12/` TEST ONLY |
| 13 | Target 2 late-joining object | Real Luau spec: missing signal connects once after Heartbeat retry. | `captures/npc-audit-pass68/round-13/` TEST ONLY |
| 14 | Target 2 client connects twice | Real Luau spec: same key twice returns one connection, callback fires once. | `captures/npc-audit-pass68/round-14/` TEST ONLY |
| 15 | Target 2 player leaves mid-connect | Real Luau spec: pending request cleaned on leave, no callback, no error/print. | `captures/npc-audit-pass68/round-15/` TEST ONLY |
| 16 | Target 2 missing service quiet, no timer side effects | Real Luau spec: missing service never errors or prints; helper uses no task delay/spawn. | `captures/npc-audit-pass68/round-16/` TEST ONLY |
| 17 | Target 2 callback after leave dropped | Real Luau spec: connection cleaned on leave and callback dropped quietly. | `captures/npc-audit-pass68/round-17/` TEST ONLY |
| 18 | Target 3 one regression per fixed nil | Every key in `FIXED_NIL_KEYS` present; no live raw external `Connect`. | `captures/npc-audit-pass68/round-18/` TEST ONLY |
| 19 | Target 3 two plain cause lines for Arslan | This doc exists with two-line cause section naming Pass 66 and Pass 68. | `captures/npc-audit-pass68/round-19/` TEST ONLY |
| 20 | Full pass 68 contract and hash guard | 26 hashes for 13 read-only names match, BETA/map identical, old 13 pass, full safe connect spec. | `captures/npc-audit-pass68/round-20/` TEST ONLY |

## Checks

- Fail-first on clean pre-fix files at `1eeb1d148`: `Ran 20 tests FAILED (failures=20)`.
- Focused pass 68 after fix: `Ran 20 tests OK`; without Luau `Ran 20 tests OK (skipped=14)`.
- Old 13 Pass 4-9 tests with pinned Luau: `RAN=13 SKIPPED=0 FAILURES=0 ERRORS=0 OLD13 OK`.
- Pass 66/67 pins: pass 66 `Ran 20 tests OK`, pass 67 `Ran 20 tests OK`.
- All NPC suite: `Ran 1367 tests OK (skipped=186)`.
- `proof_ledger.py --check`: clean, 20 `npc pass 68` TEST ONLY rows added.
- `queue_check.py`: `QUEUE OK`.
- Read-only guard: `docs/HUD-READONLY-HASHES.json` still 26 hashes for 13 names and matches live; `GuidanceHud.luau` at `ca1f...`, `HudLayout.luau` at `ffa0...` untouched. `DeepWellClient.luau` BETA and map copies byte-identical. Protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau` untouched; no movement or mine work.
- Fresh origin merge: `42362e9e3` (card audit pass 79) merged in `2b6e0a2ef` keeping both sides; pickaxe 114 and map 70 were not present in the fetched origin; final count mirror `11258`.
- 0 Studio Play frames, no Studio writes, no save and no publish.
- Owed on TahaLaptop Studio Play: check DeepWell prompt behaviour still works after the safe connection change.
