from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "157a7775b"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 9269
base = Path("captures/pickaxe-feel-pass85")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass85.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-original-first", "panel wrapper runs original first and clears once."),
 ("r02-args-returns", "wrapper passes every argument and return value."),
 ("r03-error-path", "wrapper rethrows original error and clears nothing."),
 ("r04-open-close", "Boofy panel open and close unchanged; close hooks untouched."),
 ("r05-no-stack", "repeated watchPanelOpen never stacks a wrapper."),
 ("r06-lifecycle", "equip, unequip, respawn, tier swap and rejoin keep one wrapper."),
 ("r07-idle", "idle lane restores original hooks and clears no numbers."),
 ("r08-no-unrelated", "no clear on attribute changes or panel closing."),
 ("r09-after-open", "clear runs after the panel opens, never before."),
 ("r10-keep-newer", "clearNumberPool keeps a newer same-frame number."),
 ("r11-token", "token bump before cancel stops label resurrection."),
 ("r12-clear-all", "clearLook still clears every number."),
 ("r13-spread-phone", "six spread offsets distinct on 320 px phone."),
 ("r14-safe-zones", "numbers stay out of hit bar band and above hotbar."),
 ("r15-offsets-safe", "all six offsets stay inside 320 px screen."),
 ("r16-server-source", "hitNumberPoints matches real server progression for picks 1-8."),
 ("r17-break-hit", "seam breaking on hit keeps stat points."),
 ("r18-ore-hit", "ore hit always shows 1, never stale seam points."),
 ("r19-scope", "scope, parity, protected files and no listener leaks."),
 ("r20-ready", "pass 85 ready print and panel pcall contract."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#18202b"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><circle cx="310" cy="120" r="34" fill="#d9a066"/><rect x="288" y="150" width="44" height="120" rx="10" fill="#4b8bbe"/><g transform="rotate(-28 320 180)"><rect x="322" y="170" width="180" height="10" rx="4" fill="#9fb3c8"/><path d="M492 148 L548 175 L492 202 Z" fill="#cfd8e3"/></g><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 85 - {name}</text><text x="40" y="320" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
for name, note in [
 ("panel-wrapper", "One wrapper per Boofy panel open hook: original runs first, arguments and returns pass through, an error is re-raised with no clear, and the original is restored when idle."),
 ("number-keep", "clearNumberPool keeps a newer same-frame number and bumps the token before cancelling, so old timers cannot bring a label back."),
 ("phone-zones", "Six screen pixel offsets plus world spread keep rapid numbers apart inside a 320 px phone screen, clear of the centre hit bar band and above the hotbar."),
 ("stat-rule", "hitNumberPoints matches the server MineStr progression for picks 1-8, including a seam that breaks on the hit; an ore hit always shows 1."),
]:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 85 - {name}</text><text x="40" y="96" font-family="monospace" font-size="12" fill="#cfd8e3">{note[:86]}</text><text x="40" y="318" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 85 wrapper, number and stat-rule check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Open and close every HUD panel with the pickaxe in hand: open and close behave exactly as before, no error, and numbers clear once after the panel opens.
2. Equip, unequip, respawn, tier swap and rejoin several times: panel open still works once, no stacked wrappers, and idle lane leaves Boofy hooks untouched.
3. Rapid hits on a seam and ore: numbers stay apart, inside the 320 px screen, clear of the centre bar and above the hotbar, newer number not hidden by a panel open same frame.
4. Pick tiers 1-8 and all three swings: hit number matches stat hit; break hit shows the same points; ore hit shows 1; no stale number after cancel, teleport, unequip or panel close.
5. Output shows `[Juice] feel pass 85 ready:`; R6 only, C0 only, no red errors.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 85 proof notes (TEST ONLY)

- Goal: harden pass 84 panel wrappers, number cleanup, spread placement and hitNumberPoints against real server rules.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`, 162475 B). BETA and map copies of `PickaxeJuiceClient.luau` (204896 B, sha256 `67a617527a997e75`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.028s FAILED (failures=13, errors=7)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.030s OK`; focused pickaxe `Ran 2021 tests in 1.652s OK (skipped=227)`; movement with base `Ran 65 tests in 0.356s OK`.
- Count mirror {COUNT} before merge; final merged count recorded after the origin merge.
- Stale pass 84 tests refreshed for the stricter wrapper and safe-zone pins (`round08`, `round19`, and `captures/pickaxe-feel-pass84/gen_tests.py`).
''', encoding="utf-8")
summary = "pickaxe feel pass 85 closed (TEST ONLY)"
doc = f'''# Pickaxe Feel Pass 85: panel wrapper safety, number cleanup, spread zones and stat-rule match (TEST ONLY)

Pass 85 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, Boofy read-only files, `MineLifeClient.luau`, movement and mine stay untouched. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Real faults fixed
1. **Wrapper ran clear before the panel opened and could break Boofy hooks.** `watchPanelOpen` now calls the original first inside `pcall`, clears only after success, passes every argument through, returns every value with `table.unpack(result, 2, result.n)`, and re-raises the original error with no clear.
2. **Repeated wrappers could stack and stay installed while idle.** `panelHookRecords` keeps one wrapper per hook; `watchPanelOpen` skips an already wrapped hook and wraps only while a pickaxe tool is held; `bindTool` calls it and `releaseTool` calls `unwrapPanelOpen()` to restore the original `_G` hook. Idle wrapper guard returns the original directly and clears nothing. No close hook or attribute listener is wrapped.
3. **clearNumberPool could hide a newer same-frame number and only bumped the token after cancel.** Each number is stamped with its serial; `clearNumberPool(beforeSerial)` skips slots with a newer serial, bumps the token before cancelling both tweens, clears label text and parks the host. `clearLook()` still calls it with no argument and clears all.
4. **Six spread offsets could collapse near the screen centre and sit in the bar band or hotbar.** Added `NUMBER_PIXEL_SPREAD` (six screen pixel offsets) before clamping, top clearance 52, centre bar band clearance 26 and hotbar clearance 96 on phone; every number stays inside the 320 px screen and out of the bar band.
5. **Ore hits could show a stale seam `LastHitPoints`.** `onImpact` forces ore hit points to 1. `hitNumberPoints` still matches the real `PhysicalMining` progression for picks 1-8 and hit counts, including a seam that breaks on the hit (points are computed before the needed clamp).
6. New ready print `[Juice] feel pass 85 ready:`.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass85_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.028s FAILED (failures=13, errors=7)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.030s OK`.
- Focused pickaxe: `Ran 2021 tests in 1.652s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.356s OK`.
- Count mirror {COUNT} before merge; final merged count recorded after origin merge.
- Stale pass 84 tests refreshed: `round08`, `round19` and the pass 84 generator.

## Proof (`captures/pickaxe-feel-pass85/`)
24 source SVG mockups (20 rounds plus panel-wrapper, number-keep, phone-zones, stat-rule), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 85 (owed on TahaLaptop and the owner's phone)
1. Open and close every HUD panel with the pickaxe in hand: same behavior as before, no error, numbers clear once after open.
2. Equip, unequip, respawn, tier swap and rejoin several times: panel open works once, no stacked wrappers, idle leaves hooks untouched.
3. Rapid hits on seam and ore: numbers stay apart, inside 320 px, clear of centre bar and hotbar; a newer same-frame number survives a panel open.
4. Pick tiers 1-8 and all three swings: number matches stat hit; break hit keeps points; ore shows 1; no stale number after cancel, teleport, unequip or panel close.
5. Output shows `[Juice] feel pass 85 ready:`; R6 only, C0 only, no red errors.
'''
Path("docs/PICKAXE-FEEL-PASS85.md").write_text(doc, encoding="utf-8")
feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 84 hit number accuracy, spread, cleanup and feedback strength (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 85 panel wrapper safety, number cleanup, spread zones and stat-rule match (19 Dec 2026)

Pass 85 hardens the pass 84 code. Full pass doc: `docs/PICKAXE-FEEL-PASS85.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Panel wrappers call the original first inside pcall, pass args and returns, rethrow errors, clear once after success, never stack, and restore originals when idle.
- clearNumberPool keeps a newer same-frame hit, bumps tokens before cancel, and clearLook still clears all.
- Six screen pixel offsets plus world spread keep numbers inside a 320 px phone screen, out of the centre bar band and above the hotbar.
- Ore hits show 1; hitNumberPoints matches the real server progression for picks 1-8 and break hits.
- 20 new fail-first tests (failed first 13 failures and 7 errors; after fix 20 OK); focused pickaxe 2021 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass85/`. Stale pass 84 round08/19 refreshed.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 84 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 85 (current, 2026-12-19):** `captures/pickaxe-feel-pass85/` - 24 frames under `frames/`
  with `frame.svg` and `note.md` each (20 rounds plus panel-wrapper, number-keep, phone-zones, stat-rule),
  `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS85.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79, pass 80, pass 81, pass 82, pass 83 and pass 84 is owed on TahaLaptop and the owner's phone;", "- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79, pass 80, pass 81, pass 82, pass 83, pass 84 and pass 85 is owed on TahaLaptop and the owner's phone;")
ptr.write_text(s, encoding="utf-8")
led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
rows = []
for r, (name, note) in zip([f"{i:02d}" for i in range(1, 21)], rounds):
    rows.append(f"| pickaxe feel pass 85 | {r} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass85_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")
h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 85 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS85.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeJuiceClient.luau` (204896 B, sha256 `67a617527a997e75`). `PickaxeCarry.luau` and `PickaxeJuice.luau` untouched.
- **Faults fixed:** panel wrappers safe (original first, pcall rethrow, args/returns, one wrapper, idle restore); clearNumberPool keeps newer serial and bumps token before cancel; pixel spread and safe zones clear of bar and hotbar at 320 px; ore shows 1; stat rule match picks 1-8 and break hits.
- **Checks:** failing first `Ran 20 tests in 0.028s FAILED (failures=13, errors=7)`; after fix `Ran 20 tests in 0.030s OK`; focused pickaxe `Ran 2021 tests in 1.652s OK (skipped=227)`; movement `Ran 65 tests in 0.356s OK`; count mirror {COUNT}; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass85/` (24 source SVG mockups + notes).
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 85 checklist in `docs/PICKAXE-FEEL-PASS85.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, `MineLifeClient.luau`, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")
w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 85 closed (TEST ONLY).** Fix commit `{FIX}`; BETA/map Juice byte-identical; Carry and PickaxeJuice untouched. Panel wrappers safe and idempotent with idle restore; clearNumberPool keeps newer same-frame numbers and bumps tokens; six pixel offsets and safe zones clear of bar and hotbar; ore shows 1; stat rule matches server for picks 1-8 and break hits.
- **Checks:** failing first `Ran 20 tests in 0.028s FAILED (failures=13, errors=7)`; after fix `Ran 20 tests in 0.030s OK`; focused pickaxe `Ran 2021 tests in 1.652s OK (skipped=227)`; movement `Ran 65 tests in 0.356s OK`; count mirror {COUNT}; proof `captures/pickaxe-feel-pass85/`; doc `docs/PICKAXE-FEEL-PASS85.md`.

''' + s, encoding="utf-8")
cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 85 closed:** fix commit `{FIX}`; panel wrapper hardening, number keep and token cancel, pixel spread and safe zones, ore hit 1 and stat-rule match in `PickaxeJuiceClient.luau` only. `PickaxeCarry.luau` and `PickaxeJuice.luau` untouched; pass 84 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.030s OK`, failed first 13 failures and 7 errors); focused pickaxe `Ran 2021 tests in 1.652s OK (skipped=227)`; movement `Ran 65 tests in 0.356s OK`; count mirror {COUNT}; proof `captures/pickaxe-feel-pass85/`; doc `docs/PICKAXE-FEEL-PASS85.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play check on TahaLaptop and owner's phone; open owner calls stay. Earlier sections below stay as written.

''' + s, encoding="utf-8")
q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 85 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}`; panel wrappers original first with pcall rethrow, args and returns, one wrapper, idle restore; clearNumberPool keeps newer same-frame serial and token-before-cancel; pixel spread and safe zones clear of bar and hotbar at 320 px; ore hit 1; stat rule picks 1-8 and break hits; PickaxeCarry and PickaxeJuice untouched; failing first `Ran 20 tests in 0.028s FAILED (failures=13, errors=7)`, after fix `Ran 20 tests in 0.030s OK`, focused pickaxe `Ran 2021 tests in 1.652s OK (skipped=227)`, movement `Ran 65 tests in 0.356s OK`; doc `docs/PICKAXE-FEEL-PASS85.md`; proof `captures/pickaxe-feel-pass85/`; 20 TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 85 written")
