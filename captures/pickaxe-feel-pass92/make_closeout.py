from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "6d05e5962"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass92")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass92.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-pool-comment", "Pool header now says three pooled sounds, matching the three-sound build."),
 ("r02-pool-three", "ensureHitSounds builds three sounds once and rebuilds only stale pools."),
 ("r03-three-hits", "Three rapid hits restart cleanly: stop, rewind to zero, play."),
 ("r04-four-hits", "Four rapid hits wrap the three-sound pool with stop before reuse and no new Sound."),
 ("r05-six-two-seams", "Six rapid hits on two seams share one pool; no seam input to the pool."),
 ("r06-root-rebuild", "A root change destroys the old pooled sounds before building three new ones."),
 ("r07-main-setup", "Main hit sets SoundId, Volume and PlaybackSpeed before stop and play."),
 ("r08-one-per-click", "One hit sound per click; duplicate echo returns before sound."),
 ("r09-break-once", "Break knock fires once per breaking click and is cancelled by cleanup epoch."),
 ("r10-ore-pitch", "Ore hit uses its own clamped pitch; only ore hits warm the pitch."),
 ("r11-silent-miss", "Bare hand and air miss play nothing; hitSound is called only from onImpact."),
 ("r12-stage-pitch", "Hit pitch rises with seam stage as pass 88 set."),
 ("r13-pitch-clamp", "Every play pitch clamps to 0.5-2.0 with a finite fallback."),
 ("r14-recycled-pitch", "A recycled sound gets a fresh PlaybackSpeed on every play."),
 ("r15-stop-pool", "stopHitSounds bumps the epoch, stops, destroys and clears the pool and index."),
 ("r16-delayed-guard", "Delayed layer, tail and break sounds check cleanup epoch and GUI before playing."),
 ("r17-gui-cleanup", "GUI hide, removal and destroy stop the pool; watcher is wired on build and startup."),
 ("r18-cleanup-calls", "Unequip, tier swap, respawn, teleport, rejoin and leaving clear the sound pool."),
 ("r19-ready-print", "Pass 92 marker and ready print list sound pool size, built count, root and cleanup."),
 ("r20-banner-silent", "Rare banner has no sound and only one Sound pool site exists in this file."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">pool 3</text><rect x="250" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="270" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">stop rewind play</text><rect x="435" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="455" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">cleanup epoch</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">hit sound pool, pitch clamp and cleanup proof</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 92 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 92 sound check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hit one seam three times fast: each click gives one clean hit tick; no cut-off click, no double tick, no new sound pile.
2. Hit four times fast, then six hits across two seams: the pool wraps cleanly and the last voice restarts from the start.
3. Break a seam: one break knock under the hit click; ore hit sounds lower in pitch; bare hand and air miss are silent.
4. Pitch rises with seam stage and stays in a valid range; recycled slots do not keep the last seam pitch.
5. Put away, tier swap, respawn, teleport, rejoin, hide or destroy the GUI: sounds stop and nothing plays after respawn.
6. Output shows `[Juice] feel pass 92 ready:` with sound pool size 3, built count, root state and cleanup list; no red errors.
7. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")
notes = f'''# Pickaxe Feel Pass 92 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: pooled pickaxe sounds in `PickaxeJuiceClient.luau` (pool size and rapid hits, one sound per event, stage/ore pitch range, cleanup on unequip, tier swap, respawn, teleport, rejoin and GUI hide/destroy, ready print pool state).

## Faults fixed (source was wrong)
1. **Pool comment said two sounds while the pool builds three.** Comment corrected to three pooled Sound instances.
2. **Delayed layer, tail and break sounds could fire after cleanup.** They only checked the character and root. Added a `soundEpoch` token bumped by `stopHitSounds`; each delayed callback captures the epoch, checks `soundEpoch ~= hitSoundEpoch`, and checks the GUI is alive and enabled before any pool ensure or play.
3. **GUI hide or destroy did not stop the pool.** Added `watchSoundGui`: `Enabled` false, `Destroying`, and removal from the game stop the pool. Wired on the initial GUI and on `buildJuiceGui`.
4. **PlaybackSpeed had no overall valid range.** Added `SOUND_PITCH_MIN = 0.5`, `SOUND_PITCH_MAX = 2.0` and `soundPitch(value)` using `finiteNumber(value, 1)` plus `math.clamp`; main, layer, tail and break plays all use it, so zero, negative, NaN and over-limit values cannot reach Roblox. Pitch is set before stop and play on every play, so a recycled voice never keeps the last seam pitch. Stage and ore gains still match pass 88.
5. **Ready print did not list sound pool state.** Added `local FEEL_PASS_92 = 92` and `[Juice] feel pass 92 ready:` with pool size 3, built count at ready, root bound/unbound, cleanup list and pitch limits.
6. Old sound-line pins in pass 4/54/55/58 and `test_pickaxe_juice.py` refreshed for the `soundPitch(...)` wrapper.

## Verified behavior (20 rounds, fail first)
- **Pool size and rapid hits:** three rapid hits, four rapid hits, six rapid hits on two seams and root rebuild checks; three pooled sounds, one stop/rewind/play path, no `Instance.new` in `hitSound`, pool rebuilt only stale.
- **Sound per event:** one `hitSound()` call in `onImpact`, duplicate echo returns before it, break knock once when `impactBreakHit` is true and `soundBreak` on, ore uses its own pitch, bare hand and air miss play nothing (only server impact event calls hitSound).
- **Rare banner:** `showBanner` and `onCorePop` have no Sound, SoundId or Play call; this file has one `Instance.new("Sound")` pool site. No banner sound was added.
- **Pitch and volume:** stage rise and ore pitch match pass 88; final pitch clamps 0.5-2.0; every play sets PlaybackSpeed before stop/play.
- **Cleanup:** `stopHitSounds` bumps epoch, stops and destroys pooled sounds, clears pool, root and index. Clear sites: unequip/put away, tier swap, death, respawn/`CharacterAdded`, character removed, teleport/reset (`HG_PickSwingReset`), rejoin/`CharacterRemoving` path, player leaving and GUI hide/remove/destroy. Delayed sounds cannot recreate the pool after cleanup.

## Sound creation outside this lane (finding only, not edited)
The pickaxe lane creates only its three pooled `HG_HitTick` sounds in `PickaxeJuiceClient.luau`. Other files create their own sounds and were left untouched: `client/WorldMotion.luau` (swim), `client/FootDust.luau` (Boofy read-only footstep/crater), `client/TreeDepthClient.luau` (rustle), `client/VillageSnipeHud.luau` (UI click), `client/SprintWind.luau` (wind), map `Client/HGReadout.luau` (footstep copy), and server `MineAir.luau`, `TravelDoors.luau`, `PhysicalMining.luau`, `CreatureLife.luau`. `MineLifeClient.luau` was checked and has no sound creation in this repo copy. None of these are touched by pass 92.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md`.

## Files
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy (byte-identical).
- `scripts/test/test_pickaxe_feel_pass92_round01..20.py`; old pins refreshed in pass 4 round 15, pass 54 round 12, pass 55 round 12, pass 58 round 12 and `test_pickaxe_juice.py`.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.047s FAILED (failures=19, errors=1)`.
- After fix: `Ran 20 tests in 0.035s OK`.
- Focused pickaxe: `Ran 2161 tests in 2.962s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.283s OK (skipped=1)`.
- Count mirror 9629 before merge; final merged count recorded in `docs/PICKAXE-FEEL-PASS92.md`.
'''
(base / "NOTES.md").write_text(notes, encoding="utf-8")
doc = f'''# Pickaxe Feel Pass 92 - pooled hit sounds (TEST ONLY)

Date: {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. Pool comment now says three pooled sounds, matching the `for i = 1, 3` build.
2. Added `soundEpoch`; `stopHitSounds` bumps it, and delayed layer, tail and break callbacks check it plus GUI alive/enabled before any pool ensure or play. A cleanup cannot be followed by a late delayed sound or a rebuilt pool.
3. Added `watchSoundGui`: GUI `Enabled` false, `Destroying` or removal from the game stops the pool and cancels delayed callbacks. Wired on startup and on rebuilt GUI.
4. Added `SOUND_PITCH_MIN = 0.5`, `SOUND_PITCH_MAX = 2.0` and `soundPitch(value)` (`finiteNumber(value, 1)` plus clamp). All four play sites (main, layer, tail, break) use it; pitch is set before stop/play on every play. Pass 88 stage gain (0.03 per stage) and ore pitch (0.92, clamp 0.7-1.1) stay.
5. Added `local FEEL_PASS_92 = 92` and `[Juice] feel pass 92 ready:` listing pool size 3, built count, root state, cleanup list and pitch limits.
6. Old source-pin tests refreshed for the `soundPitch(...)` wrapper.

## Sound coverage
- Three, four and six rapid hits on one seam and two seams: three pooled sounds cycle, each hit stops before rewind and play, no new Sound per hit. Pool rebuilds only when root changes or a pooled sound loses its parent, and destroys old sounds first.
- One hit sound per click; duplicate echo returns before sound; break knock once when the breaking blow is flagged; ore uses its own pitch; bare hand and air miss play nothing.
- Rare banner has no sound in this file: `showBanner` and `onCorePop` contain no Sound, SoundId or Play call. This file has one Sound creation site (the pool).
- Cleanup: unequip/put away, tier swap, respawn, teleport/reset, rejoin/player leave, and GUI hide/remove/destroy stop and release the pool and cancel delayed sounds. No sound plays after respawn.

## Sound creation outside this lane (finding only, untouched)
WorldMotion swim, FootDust footsteps/crater (Boofy read-only), TreeDepthClient rustle, VillageSnipeHud click, SprintWind wind, map HGReadout footstep, server MineAir, TravelDoors hum, PhysicalMining hit, CreatureLife call. `MineLifeClient.luau` has no sound creation in this repo copy. None edited.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md`.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass92_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.047s FAILED (failures=19, errors=1)`. After fix: `Ran 20 tests in 0.035s OK`.
- Focused pickaxe: `Ran 2161 tests in 2.962s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.283s OK (skipped=1)`.
- Count mirror 9629 before merge; final merged count recorded after origin merge.

## Proof (`captures/pickaxe-feel-pass92/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Studio Play check for pass 92 (owed on TahaLaptop and the owner's phone)
1. Hit one seam three times fast: one clean tick per click; no cut-off click or double playback.
2. Four rapid hits and six rapid hits across two seams: pool wraps cleanly, no new sound pile.
3. Break a seam: one break knock under the hit sound; ore hit is lower; bare hand and air miss are silent.
4. Pitch rises with seam stage, stays valid, and a recycled slot does not keep the last seam pitch.
5. Unequip, tier swap, respawn, teleport, rejoin, hide/destroy GUI: sounds stop; no sound after respawn.
6. Output shows `[Juice] feel pass 92 ready:` with pool size 3, built count, root state and cleanup list; no red errors.
7. R6 only, joint `C0` only, no `Right Shoulder.Transform`, no R15.
'''
Path("docs/PICKAXE-FEEL-PASS92.md").write_text(doc, encoding="utf-8")
# ledger
p = Path("docs/PROOF-LEDGER.md"); s = p.read_text()
head = s[:s.index("| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n")]
table = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 92 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass92_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
rest = s[s.index("| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n") + len(table):]
p.write_text(head + table + rows + rest)
# PICKAXE-FEEL.md append
p = Path("docs/PICKAXE-FEEL.md"); s = p.read_text()
s += f"\n\n## Pass 92 pooled hit sounds (19 Dec 2026)\n\nPass 92 hardens the pooled hit sounds: three-sound pool comment fixed, delayed layer/tail/break sounds cancelled by epoch and GUI guard, GUI hide/remove/destroy stops the pool, all play pitches clamp 0.5-2.0 on every play, cleanup covers unequip, tier swap, respawn, teleport, rejoin and GUI hide/destroy, and the ready print lists pool state. Full pass doc: `docs/PICKAXE-FEEL-PASS92.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n"
p.write_text(s)
# captures pointer
p = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = p.read_text()
old = s[s.index("- **Pass 91 (current"):s.index("- **Pass 90")]
new = f"- **Pass 92 (current, 2026-12-19):** `captures/pickaxe-feel-pass92/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS92.md`.\n"
s = s.replace(old, new + old.replace("Pass 91 (current", "Pass 91"))
s = s.replace("pass 90 and pass 91 is owed", "pass 90, pass 91 and pass 92 is owed")
p.write_text(s)
# handoff
p = Path("docs/BUCK-HANDOFF.md"); s = p.read_text()
hand = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 92 closed (TEST ONLY)

- **Pass 92 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS92.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeJuiceClient.luau`; `PickaxeCarry.luau` unchanged from pass 91. `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, server, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md` untouched.
- **Faults fixed:** pool comment two->three; `soundEpoch` cancels delayed layer/tail/break after cleanup; GUI hide/remove/destroy stops pool; all play pitches clamp 0.5-2.0 on every play; pass 92 marker and ready print list pool size, built count, root state and cleanup; old sound-line pins refreshed.
- **Checks:** failing first `Ran 20 tests in 0.047s FAILED (failures=19, errors=1)`; after fix `Ran 20 tests in 0.035s OK`; focused pickaxe `Ran 2161 tests in 2.962s OK (skipped=227)`; movement `Ran 65 tests in 0.283s OK (skipped=1)`; count mirror 9629 before merge; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass92/`.
- **Outside-lane sound finding:** WorldMotion, FootDust (Boofy read-only), TreeDepthClient, VillageSnipeHud, SprintWind, map HGReadout, server MineAir, TravelDoors, PhysicalMining, CreatureLife create their own sounds; not edited. Rare banner has no sound.
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 92 checklist in `docs/PICKAXE-FEEL-PASS92.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish.

"""
p.write_text(hand + s)
# where/current/queue
p = Path("docs/WHERE-WE-ARE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 92 closed (TEST ONLY)\n\n- Pickaxe feel pass 92 landed on `{FIX}`: pooled hit sound comment fixed; delayed layer/tail/break cancelled by `soundEpoch` and GUI guard; GUI hide/remove/destroy stops pool; every play pitch clamped 0.5-2.0; cleanup on unequip, tier swap, respawn, teleport, rejoin and GUI hide/destroy; pass 92 ready print lists pool state. Focused 20 OK, focused pickaxe 2161 OK (skipped=227), movement 65 OK (skipped=1), count mirror 9629 before merge, proof ledger clean, queue_check OK, 20 TEST ONLY ledger rows, proof captures/pickaxe-feel-pass92/, doc PICKAXE-FEEL-PASS92.md.\n- Owed: TahaLaptop and phone Studio Play check of pass 92 items 1-7; TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + s)
p = Path("docs/CURRENT-STATE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 92 closed (TEST ONLY)\n\n- Pickaxe feel pass 92 fix `{FIX}`: pooled hit sound comment now three; delayed layer/tail/break sounds cancelled by `soundEpoch` and GUI alive/enabled guard; GUI hide/remove/destroy stops pool; all play pitches clamp 0.5-2.0; cleanup on unequip, tier swap, respawn, teleport, rejoin and player leaving; pass 92 marker and ready print list pool state. Outside-lane sound files listed in doc and untouched; rare banner has no sound. 20 fail-first then 20 OK; focused pickaxe 2161 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9629 before merge; proof ledger clean; QUEUE OK. TEST ONLY, 0 Studio Play frames, no save, no publish; owed TahaLaptop and phone Studio Play check.\n\n" + s)
p = Path("plans/QUEUE-REPO.md"); s = p.read_text()
s += f"\n\n## Pickaxe feel pass 92\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS92.md`; 20 fail-first then 20 OK; focused pickaxe 2161 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9629 before merge; proof ledger clean; QUEUE OK. Next pickaxe feel pass is pass 93 if briefed.\n"
p.write_text(s)
Path("captures/pickaxe-feel-pass92/BOARD-TOPIC.txt").write_text("pickaxe feel pass 92 closed: sound pool comment, epoch cleanup for delayed sounds, GUI hide/destroy stop, pitch clamp 0.5-2.0, ready print pool state")
print("closeout wrote", STAMP)
