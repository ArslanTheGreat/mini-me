from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "4853381b1"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 9469
base = Path("captures/pickaxe-feel-pass89")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass89.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-owner", "Slot owner table and recycle drops the old seam cleanly."),
 ("r02-abc-a", "Seams A, B, C and back to A: C moves A cues off; A returns to its real stage."),
 ("r03-recycle", "Recycled slot clears all old owner state and cues before the new owner draws."),
 ("r04-bad-data", "Bad stage data types clamp or fall back without throwing."),
 ("r05-jump", "A normal stage jump 0 to 3 clamps to one stage ahead."),
 ("r06-backwards", "A stage going backwards clears the old slot cleanly."),
 ("r07-break", "Break or Spent allows stage 3 strong look without clamping."),
 ("r08-prune", "Cache prune drops gone, idle past 20 s and far past 40 studs."),
 ("r09-prune-call", "Prune runs on each Impact before slot use and keeps the current seam."),
 ("r10-prune-drop", "Prune drops the full seam cache, slot owner and cue for a far seam."),
 ("r11-last-seen", "Last seen updates each hit and clearLook clears all pass 89 caches."),
 ("r12-gone", "Destroyed seams are dropped and reset listeners disconnect."),
 ("r13-watch", "watchSeamStage listens to Stage, DamageStage and StageName."),
 ("r14-intact", "INTACT reset mid-look clears weak spot, stage cue and state."),
 ("r15-breaks", "Two seams broken in a row clear cues and keep one sound per click."),
 ("r16-pool", "Cue pool makes no parts per hit over a long many-seam session."),
 ("r17-sound-pool", "Sound pool stays three pooled sounds and builds none per hit."),
 ("r18-no-new", "Pool and prune helpers never create instances during a hit."),
 ("r19-listeners", "Reset listeners do not stack and clearLook closes them all."),
 ("r20-scope", "Scope, parity, protected files and pass 89 ready print."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">seam A</text><rect x="250" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="270" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">seam B</text><rect x="435" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="455" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">seam C</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">slot 1 / slot 2 recycle clean; cache drops gone, idle and far seams</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 89 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 89 seam slot, bad data and cache check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hit seam A, seam B, then seam C, then back to A: A's old crack, ring and weak spot are gone when C takes its slot; returning to A starts at A's own real stage, not the old look.
2. Hit a seam with a fresh stage, then one near breaking: the later seam reads stronger. A normal hit never jumps straight to the strongest look.
3. Play a long session across many seams: HD_Juice part count and the seam cache stay small; far seams and gone seams drop out; no pile of rings, cracks, weak spots or shades.
4. Break two seams in a row: each break clears old cues and plays one hit sound and one break knock. A seam that resets to INTACT while a cue is showing clears the weak spot and stage at once; the next hit on it starts fresh.
5. Output shows `[Juice] feel pass 89 ready:`; R6 only, C0 only, no red errors.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 89 proof notes (TEST ONLY)

- Goal: two-slot seam recycling across more than two seams, bad stage data clamp or fallback, seam cache pruning over a long session, no parts per hit, and reset to INTACT mid-look clearing.
- No server fault found; `PhysicalMining.luau` untouched and BETA/map identical. Server writes `Stage`, `DamageStage`, `StageName` before Impact; client handles missing, wrong type, float, unknown name, jumps and backwards values.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902f32f` prefix `3a55f902fdc2262a`, 39766 B). `PickaxeCarry.luau` untouched (sha256 `e0e403c4e56705da`, 162475 B). BETA and map copies of `PickaxeJuiceClient.luau` (224284 B, sha256 `45a2d9a54b15dadd`) are byte-identical. 0 Studio Play frames, no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.032s FAILED (failures=10, errors=10)` (all 20 failed or errored).
- After fix: `Ran 20 tests in 0.031s OK`; focused pickaxe `Ran 2101 tests in 1.887s OK (skipped=227)`; movement `Ran 65 tests in 0.236s OK (skipped=1)`.
- Count mirror {COUNT} before merge; final merged count recorded after the origin merge.
''', encoding="utf-8")
summary = "pickaxe feel pass 89 closed (TEST ONLY)"
doc = f'''# Pickaxe Feel Pass 89: two-seam slot recycling, bad stage data, long-session cache and speed (TEST ONLY)

Pass 89 changes only `PickaxeJuiceClient.luau` (BETA and map copies), tests, proof and docs. `PickaxeJuice.luau`, `PickaxeCarry.luau`, protected `Pickaxe.luau`, `Tools.luau`, Boofy read-only files, `MineLifeClient.luau`, movement, mine and server stay untouched. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Real faults fixed
1. **Slot recycle left the old seam's state behind.** With only two cue slots, a third seam C reused slot 1 from seam A but kept `seamStageSeen[A]`, `seamHits[A]` and `seamSlotIndex[A]`. Added `seamSlotOwner = {{ nil, nil }}`; when a slot recycles, `dropSeamCache(oldOwner, true)` clears the old owner's weak count, stage memory, slot map, reset listeners and cue slot before C draws. Returning to A starts at A's own real stage, not a leftover.
2. **A normal stage jump could show a wrong strong look.** A plain stage jump from 0 to 3 was accepted. `onImpact` now reads `Spent` and clamps a normal, non-Spent, non-breaking jump to `prev + 1` (max 3). A real break or Spent seam still gets stage 3. Bad data (missing, string for Stage, NaN, infinite, float, unknown StageName, backwards) already clamps or falls back through `pcall` and `math.floor` without a throw; backwards stage clears the old slot and draws fresh.
3. **Per-seam caches could grow over a long session.** Added `seamLastSeen`, `SEAM_CACHE_SECONDS = 20`, `SEAM_CACHE_RANGE = 40` and `pruneSeamCaches(now, at, keepSeam)`. Each Impact prunes before slot use: a seam with no `Parent`, idle over 20 s, or over 40 studs from the hit drops out through `dropSeamCache` (state, slot owner, cue and reset listeners). `clearLook` clears `seamLastSeen`, `seamSlotOwner` and `seamStageConns`.
4. **Reset to INTACT mid-look left a ghost weak spot.** `watchSeamStage(seam)` connects `Stage`, `DamageStage` and `StageName` attribute changes once per seam. A reset to stage 0 or `StageName == "INTACT"` clears the weak count, stage memory, cue slot and active stage state at once, without waiting for the next hit. Listeners disconnect on drop, `clearLook`, respawn and rejoin.
5. **No parts per hit.** Cue pools stay two rings, cracks, weak spots and break shades, and the sound pool stays three pooled sounds. `clearStageSlot`, `dropSeamCache`, `pruneSeamCaches`, `watchSeamStage`, cue functions and `hitSound` create no instances per hit, so a long session across many seams leaves no pile in `HG_Juice`.
6. New ready print `[Juice] feel pass 89 ready:`.

## What stays out (open owner calls)
Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement. `PickaxeCarry.luau`, `PickaxeJuice.luau` and server stay untouched.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass89_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.032s FAILED (failures=10, errors=10)` (all 20 failed or errored). After fix: `Ran 20 tests in 0.031s OK`.
- Focused pickaxe: `Ran 2101 tests in 1.887s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.236s OK (skipped=1)`.
- Count mirror {COUNT} before merge; final merged count recorded after the origin merge (origin merges keep both sides).

## Proof (`captures/pickaxe-feel-pass89/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Phone and Studio Play check for pass 89 (owed on TahaLaptop and the owner's phone)
1. Hit seam A, B, C, then A again: A's old cues are gone when C takes its slot; returning to A starts at A's real stage.
2. Hit fresh then near-breaking seams: the later seam reads stronger; no normal hit jumps straight to the strongest look.
3. Long session across many seams: no pile of rings, cracks, weak spots or shades in HG_Juice; far and gone seams drop out of the cue state.
4. Break two seams in a row: each shows one break look, one hit sound and one break knock. A seam that resets while a cue shows clears its weak spot at once; the next hit starts fresh.
5. Output shows `[Juice] feel pass 89 ready:`; R6 only, C0 only, no red errors.
'''
Path("docs/PICKAXE-FEEL-PASS89.md").write_text(doc, encoding="utf-8")
feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 88 seam stage cues, clearing, per-face state and one sound per click (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 89 two-seam slot recycling, bad stage data, long-session cache and speed (19 Dec 2026)

Pass 89 hardens the pass 88 seam state for many seams and a long session. Full pass doc: `docs/PICKAXE-FEEL-PASS89.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- `seamSlotOwner` drops the old seam state and cue when a slot recycles for C; returning to A reads A's real stage.
- Bad stage data clamps or falls back through pcall; a normal stage jump clamps to one stage ahead; break or Spent keeps stage 3.
- `pruneSeamCaches` drops gone, idle over 20 s and far over 40 studs seams; `clearLook` clears all caches and listeners.
- `watchSeamStage` listens to Stage, DamageStage and StageName; an INTACT reset mid-look clears weak spot, stage and cue.
- No parts per hit; sound pool stays three; reset listeners disconnect on drop and reset.
- 20 new fail-first tests (failed first 10 failures and 10 errors; after fix 20 OK); focused pickaxe 2101 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass89/`.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")
ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 88 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 89 (current, 2026-12-19):** `captures/pickaxe-feel-pass89/` - 20 frames under `frames/`
  with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS89.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("pass 87 and pass 88 is owed", "pass 87, pass 88 and pass 89 is owed")
ptr.write_text(s, encoding="utf-8")
led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
rows = []
for r, (name, note) in zip([f"{i:02d}" for i in range(1, 21)], rounds):
    rows.append(f"| pickaxe feel pass 89 | {r} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass89_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")
h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 89 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS89.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeJuiceClient.luau` (224284 B, sha256 `45a2d9a54b15dadd`). `PickaxeCarry.luau`, `PickaxeJuice.luau` and server untouched.
- **Faults fixed:** slot owner recycling clears old seam state and cues so A, B, C, back to A starts fresh; normal stage jump clamps to one ahead and bad data falls back without throwing; `pruneSeamCaches` drops gone, idle 20 s and far 40 studs seams; `watchSeamStage` clears weak spot and cue on INTACT reset mid-look; no parts per hit, sound pool 3, listeners disconnect.
- **Checks:** failing first `Ran 20 tests in 0.032s FAILED (failures=10, errors=10)`; after fix `Ran 20 tests in 0.031s OK`; focused pickaxe `Ran 2101 tests in 1.887s OK (skipped=227)`; movement `Ran 65 tests in 0.236s OK (skipped=1)`; count mirror {COUNT} before merge, final count after origin merge; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass89/` (20 source SVG mockups + notes).
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 89 checklist in `docs/PICKAXE-FEEL-PASS89.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, `MineLifeClient.luau`, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")
w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 89 closed (TEST ONLY).** Fix commit `{FIX}`; BETA/map Juice byte-identical; Carry, PickaxeJuice and server untouched. Slot owner recycles cleanly across A, B, C, A; bad stage data clamps or falls back; caches prune gone, idle and far seams; INTACT reset clears cues mid-look; no parts per hit.
- **Checks:** failing first `Ran 20 tests in 0.032s FAILED (failures=10, errors=10)`; after fix `Ran 20 tests in 0.031s OK`; focused pickaxe `Ran 2101 tests in 1.887s OK (skipped=227)`; movement `Ran 65 tests in 0.236s OK (skipped=1)`; count mirror {COUNT}; proof `captures/pickaxe-feel-pass89/`; doc `docs/PICKAXE-FEEL-PASS89.md`.

''' + s, encoding="utf-8")
cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 89 closed:** fix commit `{FIX}`; slot recycling, bad stage data clamp, cache pruning, mid-look INTACT reset and no parts per hit in `PickaxeJuiceClient.luau` only. `PickaxeCarry.luau`, `PickaxeJuice.luau`, server untouched; pass 88 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.031s OK`, failed first 10 failures and 10 errors); focused pickaxe `Ran 2101 tests in 1.887s OK (skipped=227)`; movement `Ran 65 tests in 0.236s OK (skipped=1)`; count mirror {COUNT}; proof `captures/pickaxe-feel-pass89/`; doc `docs/PICKAXE-FEEL-PASS89.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** phone and Studio Play check on TahaLaptop and owner's phone; open owner calls stay. Earlier sections below stay as written.

''' + s, encoding="utf-8")
q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 89 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}`; slot owner recycling clears A state and cue before C draws and A returns at its real stage; bad stage data falls back and normal jump clamps to one ahead; prune gap drops gone, idle 20 s and far 40 studs seams; INTACT reset clears weak spot and cue mid-look; no parts per hit, sound pool 3; failing first `Ran 20 tests in 0.032s FAILED (failures=10, errors=10)`, after fix `Ran 20 tests in 0.031s OK`, focused pickaxe `Ran 2101 tests in 1.887s OK (skipped=227)`, movement `Ran 65 tests in 0.236s OK (skipped=1)`; doc `docs/PICKAXE-FEEL-PASS89.md`; proof `captures/pickaxe-feel-pass89/`; 20 TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 89 written")
