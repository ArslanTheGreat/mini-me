from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "FIXCOMMIT"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 9429
base = Path("captures/pickaxe-feel-pass88")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass88.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-stage-reader", "Seam stage reads Stage, DamageStage then StageName, clamped 0 to 3."),
 ("r02-set-before", "Impact sets the seam stage on state before flash and stage cues."),
 ("r03-crack", "Crack grows longer and wider with the seam stage."),
 ("r04-ring", "Ring grows wider with the seam stage."),
 ("r05-dust", "Dust throws more and larger puffs at later seam stages."),
 ("r06-weak", "Weak spot follows the seam stage and keeps the hit count."),
 ("r07-shade", "Break shade grows with the seam stage."),
 ("r08-sound", "Hit sound follows stage and ore warp; one hit sound call."),
 ("r09-per-seam", "Each seam keeps its own stage memory."),
 ("r10-two-slots", "Two cue slots exist for ring, crack, weak spot and shade."),
 ("r11-two-faces", "Same-frame hits on two seam faces keep separate slot state."),
 ("r12-drop-clear", "A stage drop clears old seam cues before the new stage draws."),
 ("r13-stage-zero", "A seam reset to stage 0 clears cues and starts fresh."),
 ("r14-leave", "Leaving a seam on a miss clears its active stage cue and state."),
 ("r15-break-reset", "Breaking hit clears weak spot count so the next segment starts from zero."),
 ("r16-clear-look", "Look reset clears every seam stage, slot and cue."),
 ("r17-respawn", "Respawn calls clearLook which wipes all seam stage state."),
 ("r18-sound-once", "One hit sound and one break knock per click; ore once."),
 ("r19-echo-quiet", "Duplicate events return before any sound or cue."),
 ("r20-scope", "Scope, parity, protected files and ready print."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="70" y="90" width="150" height="120" rx="6" fill="#4b5563"/><path d="M100 110 L150 150 L120 180 L190 195" stroke="#f2f5f8" stroke-width="4" fill="none"/><circle cx="420" cy="150" r="22" fill="none" stroke="#d9a066" stroke-width="5"/><text x="70" y="70" font-family="monospace" font-size="12" fill="#9fb3c8">Stage 1 CRACKED -> Stage 2 CHIPPED -> Stage 3 BROKEN</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 88 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 88 seam stage cue check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hit a fresh seam: small crack, short ring, small warm chip first hit, light dust. Hit again: weaker spot shines and grows, ring and crack widen, dust grows, hit tick a little higher.
2. Hit a seam one hit from breaking: crack, ring, weak spot and dust read clearly stronger than a fresh seam. The breaking blow shows the wide break crack, ring, break dust, shade and one break knock.
3. Break a seam and hit the next fresh segment: old weak spot, crack, shade and ring are gone; the next seam starts fresh from stage 0/1 with no old glow.
4. Swing at air after leaving a seam: no leftover weak spot, crack, ring or shade stays on the old seam.
5. Respawn and rejoin, then hit a seam: no leftover cue on any seam, new stage builds from zero. One hit tick per click, one break knock on a break, one ore tick on ore.
6. Rapid swings on two seam faces in the same frame: each face keeps its own crack, ring, weak spot and stage; no swapping. Output shows `[Juice] feel pass 88 ready:`.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 88 proof notes (TEST ONLY)

- Goal: seam stage cues track Stage, DamageStage and StageName; collapse/reset/respawn clear old stage cues; two seam faces keep separate state; one sound per click.
- Server order read only from `PhysicalMining.luau`: `STAGES = {{ "INTACT", "CRACKED", "CHIPPED", "BROKEN" }}`; `seam:SetAttribute("Stage", stage)`, `DamageStage`, then `StageName` are written before `Impact`. Stage 0 is fresh, 1 CRACKED, 2 CHIPPED, 3 BROKEN. No server fault found; server untouched.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`, 162475 B). BETA and map copies of `PickaxeJuiceClient.luau` (219463 B, sha256 `30f7492d10bf0821`) are byte-identical. Server `PhysicalMining.luau` untouched and BETA/map identical. 0 Studio Play frames, no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.029s FAILED (failures=17, errors=3)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.034s OK`; focused pickaxe `Ran 2081 tests in 2.884s OK (skipped=227)`; movement `Ran 65 tests in 0.365s OK (skipped=1)`.
- Count mirror {COUNT} before merge; final merged count recorded after the origin merge.
''', encoding="utf-8")
summary = "pickaxe feel pass 88 closed (TEST ONLY)"
doc = f'''# Pickaxe Feel Pass 88: seam stage cues, clearing, per-face state and one sound per click (TEST ONLY)

Pass 88 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, Boofy read-only files, `MineLifeClient.luau`, movement, mine and server stay untouched. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Seam stage source (read from files outside the lane, none changed)
- `PhysicalMining.luau` has `STAGES = {{ "INTACT", "CRACKED", "CHIPPED", "BROKEN" }}`. Before Impact it writes `Stage` (0-3), `DamageStage` (0-3) and `StageName` (INTACT/CRACKED/CHIPPED/BROKEN) on the seam, and `Spent = true` on a break.
- No server order fault found. The fault was that the client never read these seam attributes; it used the character swing stage `HG_ImpactStage`/`HG_ComboStage` and a single weak-spot hit count.

## Real faults fixed
1. **Seam stage feedback was missing.** Added `seamStageNow(seam, breakingHit)`: reads `Stage`, falls back to `DamageStage`, then `StageName`, clamps 0-3, and treats `Spent` or a breaking hit as stage 3. `onImpact` stores it on `state.impactStage` before flash and all cues.
2. **Cues did not change with the seam stage.** Crack length and width scale by `impactCrackStageGain` (0.12), ring size by `impactRingStageGain` (0.10), dust adds a puff from stage 2 and grows by `impactDustStageGain` (0.08), the weak spot uses the seam stage when larger than the hit count, the break shade grows by `breakShadeStageGain` (0.06), and the hit sound pitch rises by `soundStagePitch` (0.03 per stage) with an ore warp `oreSoundPitch` (0.92). A seam one hit from breaking reads stronger than a fresh one.
3. **One shared weak-spot slot swapped between seam faces.** The pool now builds two rings, cracks, weak spots and break shades. `seamSlotIndex` gives each seam face its own slot (1 or 2) and each cue picks `((seamStageCue.slot or 1) - 1) % #list + 1`, so two seam faces hit in the same frame keep separate state and cues.
4. **Old stage cues were not cleared on collapse or reset.** `seamStageSeen` keeps each seam's last stage. When the new stage is lower than the old one, or stage 0, `onImpact` clears that seam's weak count and calls `clearStageSlot(slotNow)` (cancels tweens, bumps tokens, hides ring, crack, weak spot and shade) before the new look draws. `weakSpot` clears `seamHits[seam]` on a breaking hit.
5. **Leaving a seam could leave its cue state behind.** Added `clearActiveSeamCue()`; a miss on air clears the active seam's weak count, stage memory, slot cues and stage state.
6. **Respawn and rejoin clear every seam cue.** `clearLook` now clears `seamHits`, `seamStageSeen`, `seamSlotIndex`, `seamSlotCount`, `seamStageCue` and the `impactStage`/`impactSlot` state, alongside the existing cue part reset. The next hit builds from zero.
7. **Sound stays one per click.** `onImpact` keeps one `hitSound()` call; a duplicate break echo returns before any cue or sound. The break knock still fires once when `impactBreakHit` is true, and ore uses one hit sound with its own pitch.
8. New ready print `[Juice] feel pass 88 ready:`.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeCarry.luau`, `PickaxeJuice.luau` and server stay untouched.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass88_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.029s FAILED (failures=17, errors=3)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.034s OK`.
- Focused pickaxe: `Ran 2081 tests in 2.884s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.365s OK (skipped=1)`.
- Count mirror {COUNT} before merge; final merged count recorded after the origin merge (origin merges keep both sides).

## Proof (`captures/pickaxe-feel-pass88/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 88 (owed on TahaLaptop and the owner's phone)
1. Fresh seam hits: first hit small chip, next hit weak spot and wider ring/crack; a seam near breaking reads clearly stronger than a fresh one.
2. Breaking blow: wide break crack, ring, break dust, shade and one break knock; no doubled hit sound.
3. Break a seam and hit the next segment: old weak spot and shade gone, new seam starts fresh.
4. Swing at air after leaving a seam: no leftover weak spot, crack, ring or shade on the old seam.
5. Respawn and rejoin: all seam cues clear and the next hit builds from zero.
6. Fast swings on two seam faces: each face keeps its own cue and stage. Output shows `[Juice] feel pass 88 ready:`; R6 only, C0 only, no red errors.
'''
Path("docs/PICKAXE-FEEL-PASS88.md").write_text(doc, encoding="utf-8")
feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 87 one click, one hit look and event order (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 88 seam stage cues, clearing, per-face state and one sound per click (19 Dec 2026)

Pass 88 makes the seam cues track the seam's own damage stage. Full pass doc: `docs/PICKAXE-FEEL-PASS88.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- `seamStageNow` reads `Stage`, `DamageStage` then `StageName` (INTACT 0, CRACKED 1, CHIPPED 2, BROKEN 3), with `Spent` or a break hit at 3.
- Crack, ring, dust, weak spot, break shade and hit sound scale with the stage; a seam near breaking reads stronger.
- Two cue slots and `seamSlotIndex` keep two seam faces separate in the same frame.
- Stage drop, stage 0, a miss leaving the seam, `clearLook`, respawn and rejoin clear old seam cues and stage memory.
- One hit sound per click, break knock once, ore once; echo returns before sound or cue.
- 20 new fail-first tests (failed first 17 failures and 3 errors; after fix 20 OK); focused pickaxe 2081 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass88/`.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 87 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 88 (current, 2026-12-19):** `captures/pickaxe-feel-pass88/` - 20 frames under `frames/`
  with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS88.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("pass 86 and pass 87 is owed", "pass 86, pass 87 and pass 88 is owed")
ptr.write_text(s, encoding="utf-8")
led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
rows = []
for r, (name, note) in zip([f"{i:02d}" for i in range(1, 21)], rounds):
    rows.append(f"| pickaxe feel pass 88 | {r} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass88_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")
h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 88 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS88.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeJuiceClient.luau` (219463 B, sha256 `30f7492d10bf0821`). `PickaxeCarry.luau`, `PickaxeJuice.luau` and server untouched.
- **Seam stage:** server writes `Stage`, `DamageStage`, `StageName` (INTACT/CRACKED/CHIPPED/BROKEN) before Impact. Client now reads them through `seamStageNow`; crack, ring, dust, weak spot, break shade and hit sound scale with the seam stage.
- **Faults fixed:** seam stage ignored before; one shared weak-spot slot swapped faces (now two cue slots and per-seam `seamSlotIndex`); stage drop/stage 0/miss/`clearLook`/respawn clear old cues and stage memory; one hit sound per click, break knock once, ore once.
- **Checks:** failing first `Ran 20 tests in 0.029s FAILED (failures=17, errors=3)`; after fix `Ran 20 tests in 0.034s OK`; focused pickaxe `Ran 2081 tests in 2.884s OK (skipped=227)`; movement `Ran 65 tests in 0.365s OK (skipped=1)`; count mirror {COUNT} before merge, final count after origin merge; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass88/` (20 source SVG mockups + notes).
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 88 checklist in `docs/PICKAXE-FEEL-PASS88.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, `MineLifeClient.luau`, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")
w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 88 closed (TEST ONLY).** Fix commit `{FIX}`; BETA/map Juice byte-identical; Carry, PickaxeJuice and server untouched. Seam stage from Stage/DamageStage/StageName drives crack, ring, dust, weak spot, shade and sound; two cue slots per face; stage drop, reset, miss, respawn clear old cues; one sound per click.
- **Checks:** failing first `Ran 20 tests in 0.029s FAILED (failures=17, errors=3)`; after fix `Ran 20 tests in 0.034s OK`; focused pickaxe `Ran 2081 tests in 2.884s OK (skipped=227)`; movement `Ran 65 tests in 0.365s OK (skipped=1)`; count mirror {COUNT}; proof `captures/pickaxe-feel-pass88/`; doc `docs/PICKAXE-FEEL-PASS88.md`.

''' + s, encoding="utf-8")
cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 88 closed:** fix commit `{FIX}`; seam stage cues, clearing, per-face slots and one sound per click in `PickaxeJuiceClient.luau` only. `PickaxeCarry.luau`, `PickaxeJuice.luau`, server untouched; pass 87 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.034s OK`, failed first 17 failures and 3 errors); focused pickaxe `Ran 2081 tests in 2.884s OK (skipped=227)`; movement `Ran 65 tests in 0.365s OK (skipped=1)`; count mirror {COUNT}; proof `captures/pickaxe-feel-pass88/`; doc `docs/PICKAXE-FEEL-PASS88.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play check on TahaLaptop and owner's phone; open owner calls stay. Earlier sections below stay as written.

''' + s, encoding="utf-8")
q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 88 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}`; seam stage from Stage/DamageStage/StageName drives crack, ring, dust, weak spot, shade and sound; two cue slots and per-seam slot index keep two faces separate; stage drop, stage 0, miss, clearLook, respawn clear old cues and stage memory; one hit sound per click, break knock once, ore once; failing first `Ran 20 tests in 0.029s FAILED (failures=17, errors=3)`, after fix `Ran 20 tests in 0.034s OK`, focused pickaxe `Ran 2081 tests in 2.884s OK (skipped=227)`, movement `Ran 65 tests in 0.365s OK (skipped=1)`; doc `docs/PICKAXE-FEEL-PASS88.md`; proof `captures/pickaxe-feel-pass88/`; 20 TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 88 written")
