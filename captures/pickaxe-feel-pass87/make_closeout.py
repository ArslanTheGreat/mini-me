from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "0b1ac7e8b"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 9369
base = Path("captures/pickaxe-feel-pass87")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass87.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-plain-order", "Server writes MineStr and LastHitPoints before one normal Impact."),
 ("r02-break-order", "Breaking hit sends normal Impact then collapse, popCore and a breaking Impact."),
 ("r03-ore-order", "Ore hit sends one Impact with ore tier and no break event."),
 ("r04-break-drop", "Break with ore drop keeps the hit look and the CorePop banner separate."),
 ("r05-detect-break", "Normal Impact is read as the breaking hit from Spent or MineStr reaching Hits."),
 ("r06-infer-first", "Inferred break upgrades breaking flags before flash and the strong cues."),
 ("r07-strong-once", "Breaking hit shows bar, flash, arc and number once with the strong break flags."),
 ("r08-break-repeat", "A later breaking=true echo after the inferred break is dropped and consumed."),
 ("r09-late-echo", "A late break echo past 0.05 s is still dropped after a shown break."),
 ("r10-trailing-echo", "A trailing normal event after an early break event is dropped."),
 ("r11-false-true", "Normal then break events make one look and one number."),
 ("r12-break-first", "Break event one frame before Impact still makes one strong look."),
 ("r13-same-frame", "Two events in the same frame never draw twice in either order."),
 ("r14-number-order", "Number follows this click LastHitPoints before it is shown."),
 ("r15-number-this", "Number matches this hit points, not old segment points or an ore drop."),
 ("r16-fallback", "Bad or nil dealt falls back to the stat rule with break clamp."),
 ("r17-reset", "Release clears the break-shown memory for the next life."),
 ("r18-corepop", "CorePop drop banner never draws an impact look or number."),
 ("r19-scope", "Scope, parity, protected files and ready print."),
 ("r20-cycle", "Full click cycle plain, break, ore, break with ore and late echo stays one look each."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="60" y="70" width="160" height="22" rx="6" fill="#d9a066" fill-opacity="0.5"/><text x="72" y="85" font-family="monospace" font-size="12" fill="#f2f5f8">Impact false</text><rect x="260" y="70" width="160" height="22" rx="6" fill="#4b8bbe" fill-opacity="0.5"/><text x="272" y="85" font-family="monospace" font-size="12" fill="#f2f5f8">Impact true</text><text x="60" y="130" font-family="monospace" font-size="12" fill="#9fb3c8">one click -> one bar, flash, arc and number</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 87 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 87 event order check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hit a plain seam: one bar, one flash, one arc and one number with the stat points. No doubled sound or shake.
2. Hit the blow that breaks a seam: the hit shows the stronger break bar, flash, arc and shade once, and the number is the points of that breaking blow. No second look follows.
3. Hit an ore node: one ore look and a number of 1. No seam number or stale segment points.
4. Break a seam that drops ore at once: one break hit look and one separate rare ore banner; the number is the hit points, not the drop.
5. On a laggy frame or phone, hit a seam quickly: one look per click, no double or missing look. Output shows `[Juice] feel pass 87 ready:`.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 87 proof notes (TEST ONLY)

- Goal: one click draws one hit look in the right order for plain, breaking, ore and break-with-drop hits, including same-frame and reordered delivery.
- Event map read from `projects/hidden-gems-beta/src/server/PhysicalMining.luau` and `PickaxeJuiceClient.luau` (read only, server not changed):
  (a) plain seam hit: server writes `MineStr`, `LastHitPoints`, `Stage`, `DamageStage`, `StageName`, then fires `MineLifeRemotes.Impact(face, tier, trail, false)` once.
  (b) breaking hit: the same `Impact(..., false)` fires first; then `collapse`, `breakSound`, `popCore` and `Impact(..., true)` fire for the same click.
  (c) ore hit: one `Impact(face, "ore", hitColour, false)`; no break event.
  (d) break with ore drop: `Impact(..., false)`, then `CorePop` for the banner, then `Impact(..., true)` for the same click; `CorePop` carries no hit look.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`, 162475 B). BETA and map copies of `PickaxeJuiceClient.luau` (209818 B, sha256 `e23dc37a2af357bf`) are byte-identical. Server `PhysicalMining.luau` untouched and BETA/map identical. 0 Studio Play frames, no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.038s FAILED (failures=16, errors=4)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.040s OK`; focused pickaxe `Ran 2061 tests in 1.950s OK (skipped=227)`; movement `Ran 65 tests in 0.215s OK (skipped=1)`.
- Count mirror {COUNT} before merge; final merged count recorded after the origin merge.
''', encoding="utf-8")
summary = "pickaxe feel pass 87 closed (TEST ONLY)"
doc = f'''# Pickaxe Feel Pass 87: one click, one hit look and the right event order (TEST ONLY)

Pass 87 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, Boofy read-only files, `MineLifeClient.luau`, movement, mine and server stay untouched. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Event names and order (read from files outside the lane, none changed)
- Remote: `ReplicatedStorage.MineLifeRemotes.Impact(face, tier, trail, breaking)`; `CorePop(at, rank)` is the rare ore banner only.
- Seam attributes written before the Impact: `MineStr`, `LastHitPoints`, `Stage`, `DamageStage`, `StageName`, and `Spent` on a break.
- (a) Plain seam hit: one `Impact(..., false)`.
- (b) Breaking hit: `Impact(..., false)` first, then `collapse` and `popCore`, then `Impact(..., true)` for the same click.
- (c) Ore hit: one `Impact(face, "ore", hitColour, false)`, no break event.
- (d) Break that drops ore: `Impact(..., false)`, then `CorePop` banner, then `Impact(..., true)`; `CorePop` adds no bar, flash, arc or number.
- No fault found in the server order itself; the fault was how the client handled the two Impact events.

## Real faults fixed
1. **Breaking hit missed its stronger look.** The server sends the normal `false` Impact before the `true` break echo. The client drew the normal look, then dropped the `true` event as an echo. `onImpact` now reads `Spent` and `MineStr >= Hits` on the normal Impact, sets `breaking = true` before flash and all cues, and records `lastImpactBreaking = true` and `lastBreakShown = true`. The breaking click now gets the strong bar, flash, arc, crack, ring, weak spot, break dust, shade and sound.
2. **A late break echo could draw a second look.** The old echo check depended on a 0.05 s window and `lastImpactBreaking == false`. Added `breakRepeat` keyed on `lastBreakShown` for a later `breaking=true`, with no clock limit. It drops the echo and consumes the flag so the next click shows again.
3. **A break event that arrived before the normal Impact could draw twice.** Added `trailingEcho` for a normal `false` Impact after a shown break. It drops the trailing event and consumes the flag.
4. **The hit number could use wrong points.** The server writes this click's `LastHitPoints` before Impact. `onImpact` now clamps a valid `dealt` to 1-2 before `floatNumber`, falls back to `hitNumberPoints` with a break clamp when `dealt` is nil or bad, and still forces ore hits to 1. A breaking hit shows the points of that blow, not the old segment value or an ore drop.
5. **Release left the break-shown memory set.** `releaseTool` now clears `lastBreakShown = false` with the other impact dedupe fields.
6. New ready print `[Juice] feel pass 87 ready:`.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeCarry.luau` and `PickaxeJuice.luau` stay untouched.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass87_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.038s FAILED (failures=16, errors=4)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.040s OK`.
- Focused pickaxe: `Ran 2061 tests in 1.950s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.215s OK (skipped=1)`.
- Count mirror {COUNT} before merge; final merged count recorded after the origin merge (origin merges keep both sides).

## Proof (`captures/pickaxe-feel-pass87/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 87 (owed on TahaLaptop and the owner's phone)
1. Plain seam hit: one bar, flash, arc and number with the stat points, no doubled sound or shake.
2. Breaking blow: the stronger break look shows once with the breaking blow's points; no second look arrives after it.
3. Ore hit: one ore look and number 1, never stale segment points.
4. Break with ore drop: one break hit look plus one separate rare ore banner; number is the hit points.
5. Laggy frame or phone quick hits: one look per click, never two and never none. Output shows `[Juice] feel pass 87 ready:`; R6 only, C0 only, no red errors.
'''
Path("docs/PICKAXE-FEEL-PASS87.md").write_text(doc, encoding="utf-8")
feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 86 screen layers, respawn lifetime, hidden GUI and pool cleanup (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 87 one click, one hit look and event order (19 Dec 2026)

Pass 87 maps the server Impact order and fixes doubled or missing looks. Full pass doc: `docs/PICKAXE-FEEL-PASS87.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Server writes `MineStr`, `LastHitPoints` and `Stage` before the normal Impact, then sends a breaking Impact for a break click; `CorePop` is banner only.
- The normal Impact now detects a breaking click from `Spent` or `MineStr >= Hits`, so the breaking hit gets the strong look once.
- Late break echoes and trailing normal events are dropped with `lastBreakShown`; release clears it.
- Number follows this click's `LastHitPoints`, falls back with a break clamp, and ore still shows 1.
- 20 new fail-first tests (failed first 16 failures and 4 errors; after fix 20 OK); focused pickaxe 2061 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass87/`.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 86 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 87 (current, 2026-12-19):** `captures/pickaxe-feel-pass87/` - 20 frames under `frames/`
  with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS87.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("pass 85 and pass 86 is owed", "pass 85, pass 86 and pass 87 is owed")
ptr.write_text(s, encoding="utf-8")
led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
rows = []
for r, (name, note) in zip([f"{i:02d}" for i in range(1, 21)], rounds):
    rows.append(f"| pickaxe feel pass 87 | {r} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass87_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")
h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 87 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS87.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeJuiceClient.luau` (209818 B, sha256 `e23dc37a2af357bf`). `PickaxeCarry.luau`, `PickaxeJuice.luau` and server untouched.
- **Event order:** server writes `MineStr`, `LastHitPoints`, `Stage` before `Impact(face, tier, trail, false)`; a break click follows with `Impact(..., true)` after collapse/popCore; ore is one `Impact("ore", false)`; `CorePop` is banner only.
- **Faults fixed:** normal Impact detects break from `Spent` or `MineStr >= Hits` so breaking hit gets the strong look once; late break echo and trailing normal event dropped with `lastBreakShown`; number follows this click `LastHitPoints` with break clamp and ore 1; release clears break-shown memory.
- **Checks:** failing first `Ran 20 tests in 0.038s FAILED (failures=16, errors=4)`; after fix `Ran 20 tests in 0.040s OK`; focused pickaxe `Ran 2061 tests in 1.950s OK (skipped=227)`; movement `Ran 65 tests in 0.215s OK (skipped=1)`; count mirror {COUNT} before merge, final count after origin merge; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass87/` (20 source SVG mockups + notes).
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 87 checklist in `docs/PICKAXE-FEEL-PASS87.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, `MineLifeClient.luau`, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")
w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 87 closed (TEST ONLY).** Fix commit `{FIX}`; BETA/map Juice byte-identical; Carry, PickaxeJuice and server untouched. One click makes one look: breaking hit gets the strong look once from `Spent` or `MineStr >= Hits`; late break echo and trailing normal event dropped; number follows this click `LastHitPoints`; ore 1; release clears memory.
- **Checks:** failing first `Ran 20 tests in 0.038s FAILED (failures=16, errors=4)`; after fix `Ran 20 tests in 0.040s OK`; focused pickaxe `Ran 2061 tests in 1.950s OK (skipped=227)`; movement `Ran 65 tests in 0.215s OK (skipped=1)`; count mirror {COUNT}; proof `captures/pickaxe-feel-pass87/`; doc `docs/PICKAXE-FEEL-PASS87.md`.

''' + s, encoding="utf-8")
cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 87 closed:** fix commit `{FIX}`; event order and one-look-per-click fix in `PickaxeJuiceClient.luau` only. `PickaxeCarry.luau`, `PickaxeJuice.luau`, server untouched; pass 86 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.040s OK`, failed first 16 failures and 4 errors); focused pickaxe `Ran 2061 tests in 1.950s OK (skipped=227)`; movement `Ran 65 tests in 0.215s OK (skipped=1)`; count mirror {COUNT}; proof `captures/pickaxe-feel-pass87/`; doc `docs/PICKAXE-FEEL-PASS87.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play check on TahaLaptop and owner's phone; open owner calls stay. Earlier sections below stay as written.

''' + s, encoding="utf-8")
q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 87 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}`; one click one look; normal Impact detects break from Spent or MineStr >= Hits so breaking hit gets strong look once; late break echo and trailing normal event dropped with lastBreakShown; number follows this click LastHitPoints with break clamp and ore 1; release clears memory; failing first `Ran 20 tests in 0.038s FAILED (failures=16, errors=4)`, after fix `Ran 20 tests in 0.040s OK`, focused pickaxe `Ran 2061 tests in 1.950s OK (skipped=227)`, movement `Ran 65 tests in 0.215s OK (skipped=1)`; doc `docs/PICKAXE-FEEL-PASS87.md`; proof `captures/pickaxe-feel-pass87/`; 20 TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 87 written")
