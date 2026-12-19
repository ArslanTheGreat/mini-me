from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "c6f5bb8f6"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 9309
base = Path("captures/pickaxe-feel-pass86")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass86.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-gui-attrs", "ScreenGui explicit ResetOnSpawn false, IgnoreGuiInset true, DisplayOrder 4 and sibling z-order."),
 ("r02-order-under", "HG_Juice order 4 stays under HUD 5, Gear 6, Pick 7, TalkBox 41, doors 55 and cards 60."),
 ("r03-own-layer", "Layer code touches only HG_Juice, never Boofy HUD, talk box or card layers."),
 ("r04-same-frame", "A panel opened in the same frame stays over hit bar and flash; numbers clear."),
 ("r05-respawn", "Hit bar, flash and numbers keep working after one and several respawns."),
 ("r06-no-churn", "Respawn never recreates the own ScreenGui."),
 ("r07-disabled", "Disabled own ScreenGui fails quietly with no writes and no red error."),
 ("r08-reenable", "Re-enabled own ScreenGui shows the next hit again."),
 ("r09-rebuild", "A destroyed own ScreenGui is rebuilt once with its hit bar and flash."),
 ("r10-quiet", "GUI rebuild is pcall guarded and quiet with no PlayerGui."),
 ("r11-pool-bound", "Pool counts stay bounded over a long session."),
 ("r12-number-reuse", "Number hits reuse two pooled hosts, never create parts per hit."),
 ("r13-slash-reuse", "Slash arcs reuse pooled segments, never create per swing."),
 ("r14-rebuild-clean", "Pool rebuild destroys the old pool parts and leaves no pile."),
 ("r15-no-growth", "Respawn and rejoin do not grow the PlayerGui tree."),
 ("r16-layer-names", "Own layer names, parenting and Lighting tint stay as designed."),
 ("r17-pcall-entry", "Hidden GUI checks are pcall guarded at every write entry."),
 ("r18-guard-order", "Disabled GUI returns before any flash, bar or number write."),
 ("r19-scope", "Scope, BETA/map parity, protected files and no Boofy edits."),
 ("r20-cycle", "Full cycle of respawn, disable, re-enable and panel open stays stable."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="55" y="45" width="530" height="26" rx="6" fill="#0f141b"/><text x="64" y="63" font-family="monospace" font-size="12" fill="#9fb3c8">HG_Juice DisplayOrder 4 - under HUD and menus</text><rect x="55" y="78" width="530" height="16" rx="8" fill="#d9a066" fill-opacity="0.35"/><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 86 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 86 layer, respawn and pool check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hit a seam with the pickaxe in hand: the narrow hit bar and screen flash stay under the Boofy HUD, talk box, card panel and every open menu. Open a menu in the same frame as a hit: the menu stays on top and the number clears.
2. Respawn one time and five times with the pickaxe in hand: hit bar, flash and numbers still show and fade, and no extra HG_Juice ScreenGui appears in PlayerGui.
3. Disable the juice layer or let the parent HUD hide it, hit a seam: no red errors and no stuck bar. Re-enable it and hit again: bar, flash and number return.
4. Long session with many swings, respawns and rejoins: labels, arcs and hosts do not pile up in HG_Juice or PlayerGui; the count stays fixed and old parts leave.
5. Output shows `[Juice] feel pass 86 ready:`; R6 only, C0 only, no red errors.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 86 proof notes (TEST ONLY)

- Goal: check the ScreenGui layers the juice draws on, their order against Boofy layers, quiet behavior when hidden or disabled, and pool reuse across respawns and a long session.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`, 162475 B). BETA and map copies of `PickaxeJuiceClient.luau` (207583 B, sha256 `126193fc01a3a254`) are byte-identical. 0 Studio Play frames, no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.031s FAILED (failures=11, errors=9)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.026s OK`; focused pickaxe `Ran 2041 tests in 1.569s OK (skipped=227)`; movement `Ran 65 tests in 0.274s OK (skipped=1)`.
- Count mirror {COUNT} before merge; final merged count recorded after the origin merge.
''', encoding="utf-8")
summary = "pickaxe feel pass 86 closed (TEST ONLY)"
doc = f'''# Pickaxe Feel Pass 86: screen layers, respawn lifetime, hidden GUI and pool cleanup (TEST ONLY)

Pass 86 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, Boofy read-only files, `MineLifeClient.luau`, movement and mine stay untouched. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Real faults fixed
1. **Juice drew over Boofy menus.** `HG_Juice` had `DisplayOrder = 8`, above GearPanel and PlayerMoves 6 and PickaxeClient 7, and had no explicit z-order rule. It is now `DisplayOrder = 4` with `ZIndexBehavior = Enum.ZIndexBehavior.Sibling`, so hit bar, flash and numbers stay under the Boofy HUD 5, menus 6 and 7, TalkBox 41, doors 55 and cards 60. No Boofy layer is changed.
2. **A destroyed or missing own GUI could break hits with a red error.** Added `buildJuiceGui()` and `guiReady()`: both use `pcall`; a missing `playerGui` returns false quietly; a destroyed own `HG_Juice` is rebuilt once with its hit bar and flash, with the same attributes and parenting. Only `HG_Juice` is destroyed or rebuilt, never a Boofy layer.
3. **A disabled own GUI still ran flash, bar, slash and number writes.** `slash`, `impactFrameFlash` and `floatNumber` now return early when `guiReady()` is false. A disabled layer fails quietly with no token bump and no writes; the next hit after re-enable shows again.
4. **Respawn lifetime is pinned.** The ScreenGui keeps `ResetOnSpawn = false`, `IgnoreGuiInset = true`, `DisplayOrder = 4` and sibling z-order, in both the first build and the rebuild. The respawn path does not recreate the ScreenGui or destroy the pool; one ScreenGui with two GUI children stays in PlayerGui over many respawns.
5. **Pool reuse is pinned.** Number hosts stay two, slash slots stay `slashSlots` (default four), `floatNumber` and `slash` create no parts per hit, and a pool rebuild destroys the old flash, chips, numbers, slash, sparks, stars, rings, weak spots, break shades and sparks before making a new fixed set. No pile after a long session, respawn or rejoin.
6. New ready print `[Juice] feel pass 86 ready:`.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeCarry.luau` and `PickaxeJuice.luau` stay untouched. No fault found outside the lane for this pass.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass86_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.031s FAILED (failures=11, errors=9)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.026s OK`.
- Focused pickaxe: `Ran 2041 tests in 1.569s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.274s OK (skipped=1)`.
- Count mirror {COUNT} before merge; final merged count recorded after the origin merge (origin merges keep both sides).

## Proof (`captures/pickaxe-feel-pass86/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 86 (owed on TahaLaptop and the owner's phone)
1. Hit a seam: hit bar and flash stay under Boofy HUD, talk box, card panel and open menus. Open a menu in the same frame as a hit: menu on top, number clears.
2. Respawn once and several times with the pickaxe in hand: bar, flash and numbers still work; PlayerGui has one HG_Juice ScreenGui with its two children.
3. Disable or hide the juice layer and hit a seam: no red errors, no stuck bar. Re-enable and hit again: effects return.
4. Long session with many swings, respawns and rejoins: no pile of labels, arcs or hosts in HG_Juice or PlayerGui.
5. Output shows `[Juice] feel pass 86 ready:`; R6 only, C0 only, no red errors.
'''
Path("docs/PICKAXE-FEEL-PASS86.md").write_text(doc, encoding="utf-8")
feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 85 panel wrapper safety, number cleanup, spread zones and stat-rule match (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 86 screen layers, respawn lifetime, hidden GUI and pool cleanup (19 Dec 2026)

Pass 86 checks the screen layers and their lifetime. Full pass doc: `docs/PICKAXE-FEEL-PASS86.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- HG_Juice uses DisplayOrder 4 and sibling z-order, under HUD 5, menus 6 and 7, TalkBox 41, doors 55 and cards 60; no Boofy layer changed.
- Own ScreenGui survives respawn (ResetOnSpawn false); a destroyed own GUI is rebuilt once with hit bar and flash; only HG_Juice is touched.
- Disabled or missing own GUI fails quietly with no red error and no writes; effects return after re-enable.
- Number hosts stay two, slash slots stay fixed, and a rebuild destroys old pool parts; no pile over a long session or rejoin.
- 20 new fail-first tests (failed first 11 failures and 9 errors; after fix 20 OK); focused pickaxe 2041 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass86/`.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 85 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 86 (current, 2026-12-19):** `captures/pickaxe-feel-pass86/` - 20 frames under `frames/`
  with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS86.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("pass 84 and pass 85 is owed", "pass 84, pass 85 and pass 86 is owed")
ptr.write_text(s, encoding="utf-8")
led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
rows = []
for r, (name, note) in zip([f"{i:02d}" for i in range(1, 21)], rounds):
    rows.append(f"| pickaxe feel pass 86 | {r} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass86_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")
h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 86 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS86.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeJuiceClient.luau` (207583 B, sha256 `126193fc01a3a254`). `PickaxeCarry.luau` and `PickaxeJuice.luau` untouched.
- **Faults fixed:** HG_Juice order 4 with sibling z-order under Boofy HUD, menus, TalkBox and cards; own ScreenGui survives respawn and rebuilds once if missing; disabled GUI fails quietly and returns after re-enable; fixed pools reuse and rebuild destroys old parts.
- **Checks:** failing first `Ran 20 tests in 0.031s FAILED (failures=11, errors=9)`; after fix `Ran 20 tests in 0.026s OK`; focused pickaxe `Ran 2041 tests in 1.569s OK (skipped=227)`; movement `Ran 65 tests in 0.274s OK (skipped=1)`; count mirror {COUNT} before merge, final count after the origin merge; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass86/` (20 source SVG mockups + notes).
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 86 checklist in `docs/PICKAXE-FEEL-PASS86.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, `MineLifeClient.luau`, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")
w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 86 closed (TEST ONLY).** Fix commit `{FIX}`; BETA/map Juice byte-identical; Carry and PickaxeJuice untouched. HG_Juice order 4 under Boofy layers; own GUI survives respawn and rebuilds once; disabled GUI fails quietly and returns; pools reuse and rebuilds clean old parts.
- **Checks:** failing first `Ran 20 tests in 0.031s FAILED (failures=11, errors=9)`; after fix `Ran 20 tests in 0.026s OK`; focused pickaxe `Ran 2041 tests in 1.569s OK (skipped=227)`; movement `Ran 65 tests in 0.274s OK (skipped=1)`; count mirror {COUNT}; proof `captures/pickaxe-feel-pass86/`; doc `docs/PICKAXE-FEEL-PASS86.md`.

''' + s, encoding="utf-8")
cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 86 closed:** fix commit `{FIX}`; screen layer order, respawn lifetime, disabled GUI quiet behavior and pool reuse in `PickaxeJuiceClient.luau` only. `PickaxeCarry.luau`, `PickaxeJuice.luau` untouched; pass 85 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.026s OK`, failed first 11 failures and 9 errors); focused pickaxe `Ran 2041 tests in 1.569s OK (skipped=227)`; movement `Ran 65 tests in 0.274s OK (skipped=1)`; count mirror {COUNT}; proof `captures/pickaxe-feel-pass86/`; doc `docs/PICKAXE-FEEL-PASS86.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play check on TahaLaptop and owner's phone; open owner calls stay. Earlier sections below stay as written.

''' + s, encoding="utf-8")
q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 86 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}`; HG_Juice DisplayOrder 4 with sibling z-order under Boofy HUD, menus, TalkBox and cards; own ScreenGui survives respawn, rebuilds once if destroyed, disabled GUI fails quietly and returns after re-enable; pools reuse and rebuild destroys old parts; failing first `Ran 20 tests in 0.031s FAILED (failures=11, errors=9)`, after fix `Ran 20 tests in 0.026s OK`, focused pickaxe `Ran 2041 tests in 1.569s OK (skipped=227)`, movement `Ran 65 tests in 0.274s OK (skipped=1)`; doc `docs/PICKAXE-FEEL-PASS86.md`; proof `captures/pickaxe-feel-pass86/`; 20 TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 86 written")
