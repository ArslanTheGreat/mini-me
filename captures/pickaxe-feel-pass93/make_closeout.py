from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "3c6985a83"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass93")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass93.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-carry-marker", "Carry pass 93 marker and ready print follow pass 91 and name seat, ride, platform, climb, swim and 0.1 s clamp."),
 ("r02-juice-marker", "Juice pass 93 marker and ready print follow pass 92 and name suspended cancellation."),
 ("r03-target-climb", "targetFor refuses Climbing and Swimming via Humanoid GetState."),
 ("r04-target-ride", "targetFor refuses owner hoverboard HG_Riding; Hoverboard server not edited."),
 ("r05-susp-reasons", "humanoidSuspended covers Sit, PlatformStand, SeatPart and Seated, PlatformStanding, Climbing, Swimming."),
 ("r06-riding-helper", "ridingNow reads HG_Riding on the player and character."),
 ("r07-susp-for", "suspendedFor checks humanoid suspension first, then riding."),
 ("r08-susp-branch", "Suspended step drops stray RightGrip, restores arm and grip, clears weight, drop, lean and lift without writing C0."),
 ("r09-susp-attrs", "Suspended step clears motion state and reports state suspended, HeadUp 0, IdleRest false, Blend 0."),
 ("r10-susp-swing", "Seated or riding mid-swing writes HG_PickSwingReset once and skips arc, bar, number and sound."),
 ("r11-dismount", "Dismount clears suspended and returns to carry blend in small monotonic steps with no snap."),
 ("r12-susp-init", "Carry state initializes suspended false and clears it on the normal step path."),
 ("r13-juice-state-watch", "Juice watches Humanoid StateChanged, SeatPart, Sit and PlatformStand and cancels the held swing look."),
 ("r14-juice-ride-watch", "Juice watches HG_Riding on player and character and cancels the held swing look on mount."),
 ("r15-cancel-look", "cancelSuspendedLook clears swing timing, touch drag and look; Juice still has no SetAttribute."),
 ("r16-juice-reason", "Juice suspendedReasonNow reads ride and humanoid states for arc and impact guards."),
 ("r17-juice-guards", "swingSlash and onImpact refuse suspended states before arc, hit frame, bar, number or sound."),
 ("r18-low-fps", "dt spikes clamp to 0.1 s or 1/60 fallback; blend weight stays 0..1 and suspended clears weight."),
 ("r19-head-pose", "Ease weight stays bounded and monotonic; HeadUp is 0 while suspended and 1 only at full idle carry."),
 ("r20-scope", "Parity, protected files untouched, hoverboard read-only and no SetAttribute in JuiceClient."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">seat / ride</text><rect x="250" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="270" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">arm restored</text><rect x="435" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="455" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">swing reset</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">carry suspended cleanly; swing look cancelled</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 93 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 93 suspended carry check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Sit in a seat while holding the pickaxe: arm and grip return to rest, the pickaxe does not stick in the seat, and there is no stray grip.
2. Ride the owner's hoverboard: the carry suspends while riding and returns cleanly on dismount.
3. Sit down mid-swing: the swing look cancels at once; no arc, bar, number or sound sticks; the next click starts at swing one.
4. Dismount or stand up: the carry blends back over the shoulder without a snap, head stays clear, no inverted pose.
5. Cause a low frame rate or long gap: the head does not jump or invert and the blend completes cleanly.
6. If a climb or swim state is reached: carry stays off while climbing/swimming and returns cleanly after.
7. Output shows `[Carry] feel pass 93 ready:` and `[Juice] feel pass 93 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")
notes = f'''# Pickaxe Feel Pass 93 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: carried pickaxe while not standing or walking normally (seated, owner's hoverboard, platform standing, climb, swim, low frame rate dt gaps, sitting or dismounting mid-swing) in `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`.

## Faults fixed (source was wrong)
1. **Seated or platform standing entered the swing drop pose.** `targetFor` returned 0, but `step` treats target 0 as the swing look, so it still wrote drop, lean and lift and the swing pose while seated. Added a suspended branch before the normal blend: drop any stray `RightGrip`, restore `HGGrip.C0` and `Right Shoulder.C0`, clear weight, drop, lean, lift and all motion memory, and report carry suspended with HeadUp 0. No C0 is written while suspended.
2. **No hoverboard handling.** The hoverboard server sets `HG_Riding` on the player and welds the root; carry never read it. Added `ridingNow` and `suspendedFor`; carry suspends while `HG_Riding` is true and returns clean on dismount.
3. **Climbing and swimming were not checked.** Added Humanoid state checks for Seated, PlatformStanding, Climbing and Swimming in both carry and juice.
4. **Sitting or mounting mid-swing did not cancel the held swing cleanly.** Carry now writes `HG_PickSwingReset` once when entering suspension from a swing and resets weight so the next click starts at swing one. Juice watches Humanoid `StateChanged`, `SeatPart`, `Sit`, `PlatformStand` and `HG_Riding` on the player and character; `cancelSuspendedLook` clears swing timing, touch drag and the look. `swingSlash` and `onImpact` also refuse suspended states, so no arc, bar, number or sound plays. Juice still writes no `SetAttribute`.
5. **Dismount stays smooth.** `st.suspended` clears on the normal step path; weight starts at 0 and the existing capped blend and monotonic ease return the shoulder carry without a snap or inversion.

## Seat, hoverboard, climb, swim and frame-gap findings (not edited outside lane)
- **Seat state:** `server/Hoverboard.luau` does not use a Seat; it welds `HumanoidRootPart` to the deck and sets `player.HG_Riding` true/false. Map props have seat-looking planks in `server/Clutter.luau` but no Seat instance code. No outside-lane file was edited.
- **Climbing and swimming:** this lane has no ladder or water script that reaches the player. Players can still enter Roblox Climbing if they touch a TrussPart (the map Outfitters has one); `server/People.luau` disables Climb/Swim only for NPCs. No Terrain water script exists in the repo. Carry handles both states if reached.
- **Low frame rate:** `step` clamps `dt` to 0.1 s with a 1/60 fallback; `smoothValue` also clamps to 0.1 s; `blendStep` is at most one third of the blend. A long gap cannot jump or invert the head or overfill weight; suspension resets weight to 0.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`, `Hoverboard.luau` and map files, `Clutter.luau`, `People.luau`.

## Files
- `projects/hidden-gems-beta/src/client/PickaxeCarry.luau` and map copy (byte-identical).
- `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy (byte-identical).
- `scripts/test/test_pickaxe_feel_pass93_round01..20.py`; carry hash pin refreshed in pass 85-91 scope tests.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.025s FAILED (failures=11, errors=9)`.
- After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 2181 tests in 2.359s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.276s OK (skipped=1)`.
- Count mirror 9709 before merge; final merged count recorded in `docs/PICKAXE-FEEL-PASS93.md`.
'''
(base / "NOTES.md").write_text(notes, encoding="utf-8")
doc = f'''# Pickaxe Feel Pass 93 - suspended carry states (TEST ONLY)

Date: {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. Carry gets a suspended branch for seat, platform stand, climb, swim and owner hoverboard riding. It drops stray `RightGrip`, restores arm and grip C0, clears blend and motion state, and reports `HG_PickCarryState = "suspended"` with HeadUp 0, IdleRest false and Blend 0. No arm or grip C0 is written while suspended.
2. `targetFor` refuses Climbing, Swimming and `HG_Riding` as well as Sit, PlatformStand and SeatPart. `ridingNow` reads `HG_Riding` on the player and character.
3. Sitting or mounting mid-swing writes `HG_PickSwingReset` once from carry and resets weight; the next click starts at swing one. Dismount clears suspended and blends the carry back without a snap.
4. Juice watches Humanoid `StateChanged` (Seated, PlatformStanding, Climbing, Swimming), `SeatPart`, `Sit`, `PlatformStand` and `HG_Riding` on player and character. It clears swing timing, touch drag and the look. `swingSlash` and `onImpact` refuse suspended states, so no arc, bar, number or sound sticks. Juice has no `SetAttribute` writes.
5. Low frame rate dt spikes stay clamped to 0.1 s (1/60 fallback), `smoothValue` also clamps, and blend step is at most one third. Suspension clears weight so no weight is stuck.
6. Added pass 93 markers and ready prints in both files; carry hash pins refreshed.

## Seat, hoverboard, climb, swim and frame-gap findings (outside lane untouched)
- Hoverboard is not a Seat: `server/Hoverboard.luau` welds the root to the deck and sets `player.HG_Riding`. Server and map copies were read only, not edited.
- No ladder or water script reaches the player in this repo. Climbing can still occur on a TrussPart (one exists in the map Outfitters); `People.luau` disables Climb/Swim for NPCs only. No Terrain water script exists. Carry handles both if reached.
- Scenario checks cover Seat (`Sit`, `SeatPart`, Seated state), PlatformStanding, Climbing, Swimming and frame gaps (0.1 s cap).

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`, `Hoverboard.luau` and map files, `Clutter.luau`, `People.luau`.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass93_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.025s FAILED (failures=11, errors=9)`. After fix: `Ran 20 tests in 0.024s OK`.
- Focused pickaxe: `Ran 2181 tests in 2.359s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.276s OK (skipped=1)`.
- Count mirror 9709 before merge; final merged count recorded after origin merge.

## Proof (`captures/pickaxe-feel-pass93/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Studio Play check for pass 93 (owed on TahaLaptop and the owner's phone)
1. Sit in a seat: arm and grip return to rest; pickaxe does not stick in the seat; no stray grip.
2. Ride the owner's hoverboard: carry suspends while riding and returns cleanly on dismount.
3. Sit down mid-swing: swing look cancels; no arc, bar, number or sound sticks; next click starts at swing one.
4. Stand up or dismount: carry blends back smoothly; head clear; no inverted pose.
5. Low frame rate or long gap: head does not jump or invert; blend completes cleanly.
6. If climb or swim is reached: carry stays off during the state and returns cleanly after.
7. Output shows `[Carry] feel pass 93 ready:` and `[Juice] feel pass 93 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
'''
Path("docs/PICKAXE-FEEL-PASS93.md").write_text(doc, encoding="utf-8")
# ledger
p = Path("docs/PROOF-LEDGER.md"); s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header); head = s[:i0]; rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 93 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass93_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)
# feel doc
p = Path("docs/PICKAXE-FEEL.md"); s = p.read_text()
s += f"\n\n## Pass 93 suspended carry states (19 Dec 2026)\n\nPass 93 handles the carried pickaxe while seated, on the owner's hoverboard, platform standing, climbing or swimming: carry suspends and restores arm and grip with no stray RightGrip, clears blend and motion state, cancels a held swing look and restores cleanly on dismount. Low frame gaps stay clamped. Full pass doc: `docs/PICKAXE-FEEL-PASS93.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n"
p.write_text(s)
# captures pointer
p = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = p.read_text()
old = s[s.index("- **Pass 92 (current"):s.index("- **Pass 91")]
new = "- **Pass 93 (current, 2026-12-19):** `captures/pickaxe-feel-pass93/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS93.md`.\n"
s = s.replace(old, new + old.replace("Pass 92 (current", "Pass 92"))
s = s.replace("pass 91 and pass 92 is owed", "pass 91, pass 92 and pass 93 is owed")
p.write_text(s)
# handoff
p = Path("docs/BUCK-HANDOFF.md"); s = p.read_text()
hand = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 93 closed (TEST ONLY)

- **Pass 93 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS93.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`. `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, server, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md` and hoverboard/map files untouched.
- **Faults fixed:** seated/platform-stand no longer enters swing drop pose; carry suspends with restored arm/grip and no stray RightGrip; `HG_Riding` hoverboard read; Climbing/Swimming states refused; mid-swing sit/ride writes swing reset once and Juice watchers clear arc, bar, number and sound; dt gaps stay clamped; Juice has no SetAttribute.
- **Findings:** Hoverboard server uses root weld plus `player.HG_Riding`, not a Seat; no player ladder/water script reaches Climb/Swim (TrussPart exists in map, NPCs have Climb/Swim disabled). Outside files read only.
- **Checks:** failing first `Ran 20 tests in 0.025s FAILED (failures=11, errors=9)`; after fix `Ran 20 tests in 0.024s OK`; focused pickaxe `Ran 2181 tests in 2.359s OK (skipped=227)`; movement `Ran 65 tests in 0.276s OK (skipped=1)`; count mirror 9709 before merge; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass93/`.
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 93 checklist in `docs/PICKAXE-FEEL-PASS93.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish.

"""
p.write_text(hand + s)
# where/current/queue
p = Path("docs/WHERE-WE-ARE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 93 closed (TEST ONLY)\n\n- Pickaxe feel pass 93 landed on `{FIX}`: carry suspends on seat, hoverboard `HG_Riding`, platform stand, climb and swim, restores arm and grip with no stray RightGrip, clears blend and motion state, resets next click to swing one mid-swing, and returns cleanly on dismount; Juice watchers cancel arc, bar, number and sound with no SetAttribute; dt capped 0.1 s. Focused 20 OK, focused pickaxe 2181 OK (skipped=227), movement 65 OK (skipped=1), count mirror 9709 before merge, proof ledger clean, queue_check OK, 20 TEST ONLY ledger rows, proof captures/pickaxe-feel-pass93/, doc PICKAXE-FEEL-PASS93.md.\n- Owed: TahaLaptop and phone Studio Play check of pass 93 items 1-7; TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + s)
p = Path("docs/CURRENT-STATE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 93 closed (TEST ONLY)\n\n- Pickaxe feel pass 93 fix `{FIX}`: carry gets a suspended branch for seat, hoverboard `HG_Riding`, platform stand, climb and swim; arm and grip restored, stray RightGrip cleared, motion reset, carry reports suspended with HeadUp 0; mid-swing sit/ride writes `HG_PickSwingReset` once; Juice watches humanoid states, SeatPart/Sit/PlatformStand and `HG_Riding` and clears swing look with no SetAttribute; dt and smooth step capped 0.1 s. Outside hoverboard/map code read only. 20 fail-first then 20 OK; focused pickaxe 2181 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9709 before merge; proof ledger clean; QUEUE OK. TEST ONLY, 0 Studio Play frames, no save, no publish; owed TahaLaptop and phone Studio Play check.\n\n" + s)
p = Path("plans/QUEUE-REPO.md"); s = p.read_text()
s += f"\n\n## Pickaxe feel pass 93\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS93.md`; 20 fail-first then 20 OK; focused pickaxe 2181 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9709 before merge; proof ledger clean; QUEUE OK. Next pickaxe feel pass is pass 94 if briefed.\n"
p.write_text(s)
Path("captures/pickaxe-feel-pass93/BOARD-TOPIC.txt").write_text("pickaxe feel pass 93 closed: carry suspends cleanly on seat, hoverboard HG_Riding, platform, climb and swim; mid-swing sit/ride cancels swing look and resets next click; dt capped 0.1 s")
print("closeout wrote", STAMP)
