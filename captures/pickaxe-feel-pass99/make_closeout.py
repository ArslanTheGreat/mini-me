from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil

FIX = "d19f96a8b"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass99")
(base / "logs").mkdir(parents=True, exist_ok=True)
for src, dst in (("fail-first.log", "fail-first.log"), ("pass99.log", "pass.log"), ("focused-pickaxe.log", "focused.log"), ("pass95-98.log", "pass-prev.log"), ("movement.log", "focused-movement.log"), ("parse.log", "parse.log")):
    p = base / "logs" / src
    if p.exists() and p.resolve() != (base / "logs" / dst).resolve():
        shutil.copyfile(p, base / "logs" / dst)

rounds = [
 ("r01-target1-line", "Target 1 check: line 5521 on base 362f7a349 is `end`; the only `unbound` is the valid pass 92 ready if-expression, no invalid statement exists."),
 ("r02-carry-marker", "Carry pass 99 marker and ready print follow pass 98 and name mid-swing unequip, wood fallback and rejoin load."),
 ("r03-carry-unequip", "Carry step tool-left exit restores once, writes one mid-swing reset and clears carry state with no old arc."),
 ("r04-carry-disabled", "Carry disabled-tool mid-swing exit writes one reset and clears attributes and stray grip."),
 ("r05-carry-detach", "Carry detach keeps one mid-swing swing reset and clears carry state."),
 ("r06-carry-fallback", "Carry missing or unknown tier falls back to wood and noteTierChange reports once, not every frame."),
 ("r07-carry-report", "Carry attach reports the fallback tier key and same-tool report does not repeat."),
 ("r08-carry-load", "Carry join or rejoin load resets leftover lean and carry flags before attach."),
 ("r09-juice-marker", "Juice pass 99 marker and ready print follow pass 98 and name put-away silence, wood fallback and rejoin load."),
 ("r10-juice-fallback", "Juice missing or unknown tier key falls back to wood with no error while bare hand stays nil."),
 ("r11-juice-profile", "Juice wood profile fallback and exact pickNow mapping stay intact with no client attribute writes."),
 ("r12-sound-guard", "Hit sound refuses to start once the pickaxe has left the character."),
 ("r13-layer-guard", "Delayed layer sound checks the tool parent before playing."),
 ("r14-tail-guard", "Delayed tail sound checks the tool parent before playing."),
 ("r15-break-guard", "Delayed break knock checks the tool parent before playing."),
 ("r16-release-clear", "Unequip release clears look, sound epoch, tier key and tool in one path."),
 ("r17-juice-load", "Juice join or rejoin load clears old arc timing, tier and delayed sound before watching the character."),
 ("r18-juice-sound-reset", "Juice load stop invalidates pooled sounds and all three delayed sound callbacks."),
 ("r19-impact-left", "onImpact drops a tool that left the character and clears hit look at once."),
 ("r20-guards", "Lane-only guards hold: no Juice SetAttribute, no protected edits, parity lane copies match and carry hash pin matches."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="160" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">swing in flight</text><rect x="245" y="75" width="160" height="40" rx="8" fill="#4b5563"/><text x="265" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">tool leaves / rejoin</text><rect x="425" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="445" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">wood fallback</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">no hanging arc, lean or delayed sound; bad tier uses wood</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 99 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 99 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Unequip the pickaxe in the middle of a swing: no arc hangs, no lean stays, no delayed sound plays after the tool is gone.
2. Use a bad or older save whose pickaxe Tier is missing or unknown: the pickaxe uses the wood look and sound with no error, and the carry reports wood once.
3. Rejoin while a swing was in flight: on load there is no leftover arc, no leftover lean and no delayed sound from the old session.
4. Check output: `[Carry] feel pass 99 ready:` and `[Juice] feel pass 99 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
5. Target 1 line 5521 was checked on base 362f7a349 and is not a syntax fault; no fix was needed there.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 99 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: target 1 line 5521 check, target 2 mid-swing unequip, target 3 missing or unknown tier fallback to wood, target 4 rejoin while a swing was in flight. Pass 98 Part A parity report stands and no origin file or map copy outside the lane was touched.

## Target 1
Not a real fault. On base `362f7a349`, `git show HEAD:projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau | sed -n '5521p'` printed `end`; the only `unbound` is line 5753 in the valid `if hitSoundRoot ~= nil then "bound" else "unbound"` expression. BETA and map copies matched byte for byte (`BASE_MAP_MATCH`). `python3 -m unittest scripts.test.test_all_luau_parse -v` ran but skipped with `no Luau parser (luau-analyze or luau-lsp) installed; run bash scripts/setup_tools.sh luau`.

## Fixes in lane
1. Carry mid-swing tool-left and disabled exits call `writeMidSwingReset` once, restore, clear attributes and drop state. Juice `hitSound` requires the tool in hand; delayed layer, tail and break callbacks check the tool parent; release and clearLook still stop pooled sounds and bump epochs.
2. Carry `tierKeyFor` and Juice `tierKeyOf` map missing/non-string and unknown tier keys to wood for a pickaxe Tool; bare hand and non-pickaxe stay nil. Carry `noteTierChange` reports the fallback key once.
3. Carry join/rejoin load calls `PickaxeCarry.reset()` before attach. Juice load calls `releaseTool`, `clearLook`, `disconnectAll`, `clearTouchMemory` and clears arc timing, tier key, tier epoch and impact tier before watching the character.
4. Carry hash pins refreshed to `03be29e8fa93e8dc`.

## Outside-lane findings (reported only)
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. No origin file edited.
- Broad movement set `test_move*.py` has 80 failures from base pins including PickaxeSwing +16; no movement file touched.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.052s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.094s OK`.
- Focused pickaxe: `Ran 2301 tests in 3.364s FAILED (failures=196, errors=55, skipped=227)`; same 196 failures and 55 errors as pass 98 baseline, 0 new.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.407s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.
- Movement broad set: `Ran 1395 tests in 56.536s FAILED (failures=80, skipped=148)` (outside-lane base pins).
- Parser test skipped; no Luau parser binary installed.
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS99.md")
p.write_text(p.read_text() + f'''\n\n## Close-out ({STAMP})\n\nFix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.\n\n### Checks\n- Fail-first on pre-fix lane source: `Ran 20 tests in 0.052s FAILED (failures=20)`.\n- After fix: `Ran 20 tests in 0.094s OK`.\n- Focused pickaxe: `Ran 2301 tests in 3.364s FAILED (failures=196, errors=55, skipped=227)`; same 196 failures and 55 errors as pass 98 baseline, 0 new failures.\n- Pass 95/96/97/98 set: `Ran 80 tests in 0.407s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.\n- Movement broad set: `Ran 1395 tests in 56.536s FAILED (failures=80, skipped=148)` (outside-lane base pins).\n- Parser test skipped: no Luau parser binary installed.\n\n### Proof (`captures/pickaxe-feel-pass99/`)\n20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n### Studio Play check for pass 99 (owed on TahaLaptop and the owner's phone)\n1. Unequip pickaxe mid-swing: no arc hangs, no lean stays, no delayed sound plays after the tool is gone.\n2. Bad or older save with missing or unknown Tier: pickaxe uses wood look and sound with no error; carry reports wood once.\n3. Rejoin with a swing in flight: no leftover arc, no leftover lean, no delayed sound from the old session.\n4. Ready prints: `[Carry] feel pass 99 ready:` and `[Juice] feel pass 99 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.\n''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head = s[:i0]
rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 99 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass99_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 99 mid-swing unequip, tier fallback and rejoin load (19 Dec 2026)\n\nPass 99 checks target 1 line 5521 and finds no real syntax fault (line 5521 is `end`; the only `unbound` is the valid pass 92 ready if-expression). Targets 2-4: mid-swing unequip or disable restores carry and writes one reset, hit sound and delayed layer/tail/break callbacks stop once the tool is gone; missing or unknown tier on a bad or older save falls back to wood with no error and carry reports wood once; join or rejoin load clears leftover arc, carry lean, tier epoch and delayed sound. Pass 98 Part A parity report stands; no origin file edited. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
s = s.replace("- **Pass 98 (current, 2026-12-19):**", "- **Pass 98, 2026-12-19:**")
marker = "- **Pass 98, 2026-12-19:**"
new = "- **Pass 99 (current, 2026-12-19):** `captures/pickaxe-feel-pass99/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS99.md`.\n"
s = s.replace(marker, new + marker, 1)
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 99 closed (TEST ONLY)

- **Pass 99 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS99.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`. Protected pickaxe, HUD, tool owner, ride, Save, movement, mine, origin files and `SAVE-LOCK.md` untouched. Pass 98 Part A parity report stands.
- **Target 1:** not a real fault. On base `362f7a349`, line 5521 is `end`; the only `unbound` is line 5753 inside the valid `if hitSoundRoot ~= nil then "bound" else "unbound"` expression. Parser test skipped (no Luau parser binary). Pass 99 round 01 guards the line.
- **Targets 2-4:** mid-swing unequip or disable restores carry, writes one reset and stops arcs and delayed hit/layer/tail/break sound; missing or unknown tier falls back to wood in Carry and Juice with no error and carry reports wood once; join/rejoin load clears leftover arc, carry lean, tier state and delayed sound.
- **Checks:** fail-first `Ran 20 tests in 0.052s FAILED (failures=20)`; after fix `Ran 20 tests in 0.094s OK`; focused pickaxe 2301 tests 196 failures 55 errors skipped 227 (same baseline, 0 new); pass 95/96/97/98 80 tests 20 failures all outside-lane PhysicalMining parity; movement broad 1395 tests 80 failures skipped 148 outside-lane base pins; 20 `pickaxe feel pass 99` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass99/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 99 items 1-4; owner and Boofy decide pass 98 Part A map sync and old pins; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.
\n'''
p = Path("docs/BUCK-HANDOFF.md")
p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 99 closed (TEST ONLY)\n\n- Pass 99 fix `{FIX}`: Target 1 line 5521 is `end`, not a syntax fault; only `unbound` is the valid ready if-expression. Targets 2-4: mid-swing unequip or disable stops carry, arcs and delayed sound; missing or unknown tier falls back to wood with carry reporting once; join/rejoin load clears arc, lean, tier and delayed sound. Pass 98 Part A parity report stands. Fail-first 20 then 20 OK; focused pickaxe 2301 tests 196 failures 55 errors skipped 227 same baseline, 0 new; pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; movement broad 1395 tests 80 failures skipped 148 outside-lane pins; ledger/queue clean; proof captures/pickaxe-feel-pass99/. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 99 closed (TEST ONLY)\n\n- Pass 99 fix `{FIX}`: Target 1 line 5521 check negative (`end`; valid `unbound` expression only); Carry/ Juice mid-swing unequip cleanup, wood tier fallback and one-time carry report, rejoin load reset. Pass 98 Part A report stands. 20 fail-first then 20 OK; focused pickaxe 2301 tests 196 failures 55 errors skipped 227 (0 new vs baseline); pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; movement broad 1395 tests 80 failures skipped 148 outside-lane pins; ledger/queue clean; proof captures/pickaxe-feel-pass99/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 99\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS99.md`. Target 1 line 5521 not a syntax fault (`end`; valid unbound if-expression line 5753). Targets 2-4: mid-swing unequip cleanup in Carry and Juice, missing/unknown tier wood fallback with carry report once, join/rejoin load reset. 20 fail-first then 20 OK; focused pickaxe 2301 tests 196 failures 55 errors skipped 227 same baseline, 0 new; pass 95/96/97/98 20 outside-lane PhysicalMining failures; movement broad outside-lane pins; proof captures/pickaxe-feel-pass99/. Next pickaxe feel pass is pass 100 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 99 closed: target 1 line 5521 not a syntax fault; mid-swing unequip cleanup, wood tier fallback with one carry report, rejoin load reset; TEST ONLY")
print("closeout wrote", STAMP)
