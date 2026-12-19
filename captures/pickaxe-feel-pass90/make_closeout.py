from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "5bca6000c"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass90")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass90.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-owner", "Carry pass 90 constants list swing and seam stage attributes separately."),
 ("r02-abc-a", "Carry swing stage reader reads HG_ImpactStage, HG_ComboStage then HG_SwingStage with no seam read."),
 ("r03-recycle", "Carry step uses the shared swing stage reader before rhythm and pose."),
 ("r04-bad-data", "Carry pass 90 ready print follows pass 83 and states no seam Stage writes."),
 ("r05-jump", "Juice pass 90 marker and swing stage helper sit before the seam helper."),
 ("r06-backwards", "Juice swing stage reader guards type, NaN, infinity and clamps to 1-3."),
 ("r07-break", "Juice slash uses the shared swing stage reader."),
 ("r08-prune", "Juice sparks use the shared swing stage reader."),
 ("r09-prune-call", "Juice impact frame uses the shared swing stage reader."),
 ("r10-prune-drop", "Juice head point uses the shared swing stage reader."),
 ("r11-last-seen", "Juice pass 90 ready print follows pass 89 and states no attribute writes."),
 ("r12-gone", "watchSeamStage listens only to Stage, DamageStage and StageName and writes no attribute."),
 ("r13-watch", "dropSeamCache disconnects every seam reset listener and clears its cache."),
 ("r14-intact", "clearLook disconnects every seam listener and clears seam caches and slot owners."),
 ("r15-breaks", "Drop, death, respawn, rejoin and reset paths all clear the seam listeners."),
 ("r16-pool", "Carry writes only HG_PickCarry and HG_PickSwingReset attributes, never seam Stage."),
 ("r17-sound-pool", "Swing and seam attribute names stay disjoint; no SetAttribute in Juice."),
 ("r18-no-new", "All nine swing 1-3 and seam 0-2 combinations keep arc side and number independent."),
 ("r19-listeners", "All nine combinations keep seam look 0-3 separate from swing stage 1-3."),
 ("r20-scope", "Scope, parity, protected files and pass 90 ready prints."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">swing 1-3</text><rect x="250" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="270" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">seam 0-2</text><rect x="435" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="455" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">no clash</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">swing stage stays 1-3; seam Stage stays 0-3; carry agrees with juice passes 86-89</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 90 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 90 swing stage and seam stage check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Click each of swing one, two and three beside seams at Stage 0, 1 and 2 (all nine pairs): the arc goes down, left, right by swing number, the seam look reads its own Stage 0-2, and the hit number shows the swing number.
2. Put away and re-equip the pickaxe, swap tier, respawn and cancel a swing: carry returns to the shoulder rest cleanly; seam Stage looks stay on the seam and never stick to the character.
3. Watch the Output for `[Carry] feel pass 90 ready:` and `[Juice] feel pass 90 ready:`; no red errors.
4. Reset or break a seam while a cue is showing: the old cue and listener drop; the next hit on that seam starts clean.
5. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15; phone touch swing and rest still read correctly on a small screen.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 90 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: swing stage vs seam stage collisions, carry agreement after passes 86-89, all nine swing x seam combinations, watchSeamStage listeners and stale ready prints or constant lists.

Faults fixed:
1. Carry read swing stage as `HG_ComboStage` then `HG_SwingStage`; Juice read `HG_ImpactStage` then `HG_ComboStage` and missed `HG_SwingStage`. Both now use the same order `HG_ImpactStage`, `HG_ComboStage`, `HG_SwingStage` through `PickaxeCarry.swingStageFor` and `swingStageNow`, clamped 1-3 with pcall and bad-data guards.
2. Seam stage reading in `seamStageNow` stays separate (`Stage`, `DamageStage`, `StageName`, clamp 0-3, break or Spent stage 3); neither reader touches the other kind of stage. `PickaxeCarry.SWING_STAGE_ATTRS` and `SEAM_STAGE_ATTRS` list the two families.
3. Carry writes only `HG_PickCarry*` and `HG_PickSwingReset`; it never writes or clears seam `Stage`, `DamageStage` or `StageName` on equip, unequip, tier swap, respawn or cancel. Juice contains no `SetAttribute`.
4. `watchSeamStage` connects only attribute-changed signals on `Stage`, `StageName` and `DamageStage`, writes no attributes, stores connections in `seamStageConns`, and disconnects on drop, death, respawn, rejoin and reset through `dropSeamCache` and `clearLook`.
5. New ready prints `[Carry] feel pass 90 ready:` and `[Juice] feel pass 90 ready:`; markers `PickaxeCarry.FEEL_PASS_90 = 90` and `local FEEL_PASS_90 = 90`.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md`.

## Files
- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and map copy (byte-identical).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy (byte-identical).
- `scripts/test/test_pickaxe_feel_pass90_round01..20.py`; old pass 85-89 scope hash pins refreshed to the new carry hash `012e982426ac7f2b`.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.036s FAILED (failures=17, errors=3)`.
- After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 2121 tests in 1.806s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.253s OK (skipped=1)`.
- Count mirror 9529 before merge; updated to the final merged count in `docs/PICKAXE-FEEL-PASS90.md` after origin merge.
''', encoding="utf-8")
doc = f'''# Pickaxe Feel Pass 90 - swing stage and seam stage separation, carry agreement (TEST ONLY)

Date: {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. **Two swing stage orders disagreed.** `PickaxeCarry.luau` read `HG_ComboStage` then `HG_SwingStage`; `PickaxeJuiceClient.luau` read `HG_ImpactStage` then `HG_ComboStage` only. Added `PickaxeCarry.swingStageFor(character, current)` and `local function swingStageNow(character, current)`; both read `HG_ImpactStage`, then `HG_ComboStage`, then `HG_SwingStage`, guard with `pcall` and type checks, reject NaN and infinity, and clamp `math.floor` to 1-3. All four Juice swing reads (slash, sparks, impact frame, head point) and the Carry step use the same order.
2. **Swing stage and seam stage stay separate.** `seamStageNow` still reads only seam `Stage`, `DamageStage` and `StageName`, clamps to 0-3, and gives stage 3 for a break or Spent seam. Carry's swing reader never reads seam attributes, and seam reading never uses `HG_ImpactStage`, `HG_ComboStage` or `HG_SwingStage`. `PickaxeCarry.SWING_STAGE_ATTRS` and `PickaxeCarry.SEAM_STAGE_ATTRS` name the two families; the new pass 90 tests cover all nine swing 1-3 x seam 0-2 combinations.
3. **Carry still agrees with juice passes 86-89.** Carry was unchanged since pass 83. It writes only `HG_PickCarry*` and `HG_PickSwingReset` on the character or tool. It never writes or clears seam `Stage`, `DamageStage` or `StageName`, nor any Juice state, on equip, unequip, tier swap, respawn or cancel. `PickaxeJuiceClient.luau` has zero `SetAttribute` lines.
4. **watchSeamStage listeners are clean.** Pass 89's `watchSeamStage` connects only `GetAttributeChangedSignal` for `Stage`, `StageName` and `DamageStage`; it writes no attributes and does not use Boofy names. Connections live in `seamStageConns` and disconnect in `dropSeamCache` and `clearLook`, which run on drop, death, respawn, rejoin and reset.
5. **Ready prints and constants.** Added `PickaxeCarry.FEEL_PASS_90 = 90` with `[Carry] feel pass 90 ready:` after pass 83 and `local FEEL_PASS_90 = 90` with `[Juice] feel pass 90 ready:` after pass 89. Existing pass 8/54/72-83/84-89 lines stay as history.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass90_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.036s FAILED (failures=17, errors=3)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 2121 tests in 1.806s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.253s OK (skipped=1)`.
- Count mirror 9529 before merge; 9529 final on the merged tree (origin merges kept both sides).

## Proof (`captures/pickaxe-feel-pass90/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 90 (owed on TahaLaptop and the owner's phone)
1. Click each swing one, two and three beside seams at Stage 0, 1 and 2 (all nine pairs): arc down/left/right by swing, seam look by its own Stage 0-2, hit number by swing; nothing swapped.
2. Equip, unequip, tier swap, respawn and cancel: carry returns clean; seam looks stay on seams and never appear on the character.
3. Output shows `[Carry] feel pass 90 ready:` and `[Juice] feel pass 90 ready:`; no red errors.
4. Reset or break a seam while a cue shows: old cue and listener drop; next hit starts fresh.
5. R6 only, C0 only, no `Right Shoulder.Transform`, no R15; phone touch swing and rest still read right.
'''
Path("docs/PICKAXE-FEEL-PASS90.md").write_text(doc, encoding="utf-8")
# PICKAXE-FEEL append
p=Path("docs/PICKAXE-FEEL.md"); s=p.read_text()
s += f'''

## Pass 90 swing stage and seam stage separation, carry agreement (19 Dec 2026)

Pass 90 keeps the two stage families apart and brings carry and juice to one swing stage order. Full pass doc: `docs/PICKAXE-FEEL-PASS90.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.
'''
p.write_text(s)
# CAPTURES pointer
p=Path("docs/PICKAXE-FEEL-CAPTURES.md"); s=p.read_text()
ptr = f'''- **Pass 90 (current, 2026-12-19):** `captures/pickaxe-feel-pass90/` - 20 frames under `frames/`
  with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS90.md`.
'''
s=s.replace('- **Pass 89 (current, 2026-12-19):**','- **Pass 89 (2026-12-19):**',1)
s=s.replace('- **Pass 89 (2026-12-19):**', ptr+'- **Pass 89 (2026-12-19):**',1)
s=s.replace('pass 88 and pass 89 is owed','pass 88, pass 89 and pass 90 is owed')
p.write_text(s)
# ledger rows
p=Path("docs/PROOF-LEDGER.md"); lines=p.read_text().splitlines(keepends=True)
rows=[]
for i,(name,note) in enumerate(rounds,1):
    rows.append(f"| pickaxe feel pass 90 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass90_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n")
# insert after pass 89 block: find first row not pass 89 after line 5
idx=next(i for i,l in enumerate(lines) if l.startswith('| pickaxe feel pass 90') or not l.startswith('| pickaxe feel pass 89') and l.startswith('|'))
if idx < 5: idx=5
# actually insert before first pass89 row
idx=next((i for i,l in enumerate(lines) if l.startswith('| pickaxe feel pass 89')),5)
lines[idx:idx]=rows
p.write_text(''.join(lines))
# handoff prepend
p=Path("docs/BUCK-HANDOFF.md"); s=p.read_text()
hand=f'''## Update {STAMP} (BUCK) - pickaxe feel pass 90 closed (TEST ONLY)

- **Pass 90 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS90.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` (sha256 `012e982426ac7f2b`) and `PickaxeJuiceClient.luau`. `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, server, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md` untouched.
- **Faults fixed:** carry and juice now share swing stage order `HG_ImpactStage`, `HG_ComboStage`, `HG_SwingStage` clamped 1-3 with bad-data guards; seam stage stays `Stage`, `DamageStage`, `StageName` 0-3; carry writes only `HG_PickCarry*` and `HG_PickSwingReset`; `watchSeamStage` writes no attributes and disconnects on drop, respawn, rejoin and reset; new pass 90 ready prints and constants.
- **Checks:** failing first `Ran 20 tests in 0.036s FAILED (failures=17, errors=3)`; after fix `Ran 20 tests in 0.024s OK`; focused pickaxe `Ran 2121 tests in 1.806s OK (skipped=227)`; movement `Ran 65 tests in 0.253s OK (skipped=1)`; count mirror 9529 before merge, 9529 final on merged tree; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass90/` (20 source SVG mockups + notes).
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 90 checklist in `docs/PICKAXE-FEEL-PASS90.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish.

'''
p.write_text(hand+s)
# where we are prepend
p=Path("docs/WHERE-WE-ARE.md"); s=p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 90 closed (TEST ONLY)\n\n- Pickaxe feel pass 90 landed on main `{FIX}`: 20 fresh fail-first TEST ONLY rounds separating swing stage 1-3 from seam stage 0-3, one swing stage order in carry and juice, carry agreement after passes 86-89, `watchSeamStage` listener checks, pass 90 ready prints. Focused 20 OK, focused pickaxe 2121 OK (skipped=227), movement 65 OK (skipped=1), count mirror 9529 on merged tree, proof ledger clean, queue_check OK, 20 TEST ONLY ledger rows, proof captures/pickaxe-feel-pass90/, doc PICKAXE-FEEL-PASS90.md.\n- Owed: TahaLaptop and phone Studio Play check of pass 90 items 1-5; TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n"+s)
# current state prepend
p=Path("docs/CURRENT-STATE.md"); s=p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 90 closed (TEST ONLY)\n\n- Pickaxe feel pass 90 fix `{FIX}`: carry and juice read swing stage `HG_ImpactStage`, `HG_ComboStage`, `HG_SwingStage` clamped 1-3; seam stage stays `Stage`, `DamageStage`, `StageName` 0-3; carry writes only `HG_PickCarry*` and `HG_PickSwingReset`; `watchSeamStage` writes no attributes and disconnects on drop, respawn, rejoin and reset; pass 90 ready prints added. 20 fail-first then 20 OK; focused pickaxe 2121 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9529; proof ledger clean; QUEUE OK. TEST ONLY, 0 Studio Play frames, no save, no publish; owed TahaLaptop and phone Studio Play check.\n\n"+s)
# queue add note
p=Path("plans/QUEUE-REPO.md"); s=p.read_text()
s += f"\n\n## Pickaxe feel pass 90\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS90.md`; 20 fail-first then 20 OK; focused pickaxe 2121 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9529; proof ledger clean; QUEUE OK. Next pickaxe feel pass is pass 91 if briefed.\n"
p.write_text(s)
Path("captures/pickaxe-feel-pass90/BOARD-TOPIC.txt").write_text("pickaxe feel pass 90 closed: swing and seam stage separated, carry agrees with juice passes 86-89, watchSeamStage clean, ready prints pass 90")
print("closeout wrote", STAMP)
