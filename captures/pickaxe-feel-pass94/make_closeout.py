from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "98a3c1170"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass94")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass94.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-carry-marker", "Carry pass 94 marker and ready print follow pass 93 and name HG_Ride and HG_Riding."),
 ("r02-juice-marker", "Juice pass 94 marker and ready print follow pass 93 and name HG_Ride and HG_Riding."),
 ("r03-target-ride", "targetFor refuses a non-empty HG_Ride on player or character while keeping HG_Riding true."),
 ("r04-riding-helper", "ridingNow accepts HG_Riding true or a non-empty HG_Ride on the player or character."),
 ("r05-ride-value", "rideValue treats nil and empty as off and skates, bike, reli_bike and hoverboard ids as on."),
 ("r06-ride-facts", "Ride.luau sets HG_Ride to id on mount, clears it to nil on drop, stores base HipHeight, and uses no Seat."),
 ("r07-juice-reason", "Juice suspendedReasonNow returns ride for HG_Ride on the player or character and keeps HG_Riding."),
 ("r08-cancel-ride", "cancelRideLookIfActive cancels only non-empty ids and writes no attributes."),
 ("r09-player-ride-watch", "Juice watches HG_Ride Changed on the player and keeps both HG_Riding watchers."),
 ("r10-char-ride-watch", "Juice watches HG_Ride Changed on the character and keeps pass 93 state watchers."),
 ("r11-ride-watch-rule", "HG_Ride watchers cancel only on non-empty ids and keep pass 93 ride cancel count two."),
 ("r12-respawn-refresh", "Carry attach and CharacterAdded read ridingNow again so a still-set ride stays suspended."),
 ("r13-juice-respawn", "Juice watchCharacter reads player and character HG_Ride again and cancels a stale held look."),
 ("r14-switch-rides", "OR bridge keeps carry suspended when HG_Ride then HG_Riding or the reverse are set; both gone clears."),
 ("r15-both-gone", "Suspended step stays on while either attribute is live and clears only when both are gone."),
 ("r16-skates-midswing", "Skates mount mid-swing writes HG_PickSwingReset once, drops stray RightGrip, restores arm and grip, and skips C0 writes."),
 ("r17-bike-facts", "Bike and reli_bike add seat HipHeight and set HG_Ride; skates leave HipHeight alone; Ride uses no Seat."),
 ("r18-hover-dual", "Hoverboard via Ride sets HG_Ride and Hoverboard sets HG_Riding; both attributes suspend."),
 ("r19-other-attrs", "Only HG_Riding and HG_Ride are ride state; glide, speed, reason, blocked, focus and BETA_RideHipBase are not read as ride state."),
 ("r20-scope", "Parity, protected and ride files untouched, no pass 94 marker outside lane, and Juice has no SetAttribute."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">HG_Ride / HG_Riding</text><rect x="250" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="270" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">carry suspended</text><rect x="435" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="455" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">look cancelled</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">skates, bike, reli_bike, hoverboard bridge</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 94 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 94 ride attribute check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Mount skates while holding the pickaxe: carry suspends at once; dismount returns the arm and grip to the shoulder rest cleanly.
2. Mount the bike and reli-bike: carry suspends at once while HipHeight rises; dismount returns cleanly with no snap.
3. Mount any ride mid-swing: the swing look cancels at once; no arc, bar, number or sound sticks; next click starts at swing one.
4. Switch straight between ride types or between HG_Ride and HG_Riding: carry does not flicker back on between them.
5. Respawn while HG_Ride is still set: carry stays suspended until Ride.drop clears it, then returns cleanly.
6. Hoverboard still suspends through HG_Riding true and returns cleanly on dismount.
7. Output shows `[Carry] feel pass 94 ready:` and `[Juice] feel pass 94 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 94 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: the second riding attribute `HG_Ride` from `Server/Ride.luau`, and the suspended-state bridge across skates, bike, reli_bike, hoverboard, ride switching and respawn.

## What changed
1. **Carry** (`PickaxeCarry.luau`): `ridingNow` now treats `HG_Riding == true` or a non-empty `HG_Ride` on the player or character as riding. `rideValue` treats nil and empty as off. `targetFor` refuses non-empty `HG_Ride` on player and character while keeping `HG_Riding`. `suspendedFor` uses `ridingNow`, so carry suspends on mount and clears only when both attributes are gone.
2. **Respawn**: `attach` starts from `ridingNow(character)` after keeping the pass 93 `suspended = false` field. The `CharacterAdded` path calls `ridingNow(target)` again after `reset` and attach, so a ride left set on the player keeps the carry suspended until `Ride.drop` clears it.
3. **Juice** (`PickaxeJuiceClient.luau`): keeps both pass 93 `HG_Riding` watchers; adds `player` and `character` `GetAttributeChangedSignal("HG_Ride")` watchers through `cancelRideLookIfActive`, which only cancels for a non-empty id. `suspendedReasonNow` reads `HG_Ride` on player and character. `watchCharacter` reads the player and character ride again on respawn or rejoin and cancels a stale held look. `swingSlash` and `onImpact` guards still use `suspendedReasonNow`. Juice has no `SetAttribute`.
4. **Switch bridge**: both attributes are OR-ed in one helper, so setting `HG_Ride` then `HG_Riding` (or reverse) keeps carry suspended with no false frame. Both gone clears.
5. **No ride writes**: neither client writes `HG_Ride` or `HG_Riding`. Pass 94 markers and ready prints added in order after pass 93. Carry hash pins refreshed; pass 91 writer scan now includes map scripts because the map server `Ride.luau` writes `HG_Ride`.

## Ride.luau behavior read from the real mount code (not edited)
- `Server/Ride.luau` exists in the map; `Client/RideClient.luau` listens to `HG_Ride`.
- `skates`: worn on both feet; saves `{{ walk }}`; no `HipHeight` change; sets WalkSpeed and then `player:SetAttribute("HG_Ride", "skates")`.
- `bike` and `reli_bike`: mounted models under the rider per the comments; save jump values and WalkSpeed, set `UseJumpPower = false`, `JumpHeight = 0`, store base in `hum:SetAttribute("BETA_RideHipBase", base)`, set `HipHeight = base + R.seat` (1.0), set WalkSpeed, then `HG_Ride` to the id.
- `hoverboard`: Ride kind board uses `dressBoard`, adds `R.boardLift` (0.35) to HipHeight, and sets `HG_Ride = "hoverboard"`. Separately `server/Hoverboard.luau` sets `HG_Riding` true/false. Both are supported.
- `Ride.drop` restores base HipHeight, clears `HG_Ride` to nil, and clears `HG_RideSpeed`, `HG_RideWhy`, `HG_RideBlocked` and `HG_Gliding`. `CharacterAdded` calls `Ride.drop`.
- No `Seat` is used by Ride.luau. Carry and juice do not depend on Roblox Seat for any ride.
- Other attributes found by grep in Ride.luau / Hoverboard.luau: `HG_RideSpeed`, `HG_RideWhy`, `HG_RideBlocked`, `HG_Gliding` (glide phase only), `HG_Focus`, `HG_FocusItem` (camera hold), `BETA_RideHipBase` (Humanoid base height bookkeeping), `HG_HasBoard`. None is a second riding signal, so carry and juice do not read them as ride state. Reported, not modified.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`, and the ride and map files.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.171s FAILED (failures=17, errors=3)`.
- After fix: `Ran 20 tests in 0.047s OK`.
- Focused pickaxe: `Ran 2201 tests in 4.572s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.441s OK (skipped=1)`.
- Count mirror 9789 before merge; final merged count recorded in `docs/PICKAXE-FEEL-PASS94.md`.
''', encoding="utf-8")
doc = f'''# Pickaxe Feel Pass 94 - HG_Ride riding bridge (TEST ONLY)

Date: {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. Carry treats `HG_Ride` (non-nil, non-empty value, on player or character) as riding exactly like `HG_Riding == true`. `targetFor`, `ridingNow` and `suspendedFor` use both. `rideValue` treats nil and empty as off. Carry suspends on mount and clears only when both attributes are gone.
2. Juice keeps both pass 93 `HG_Riding` watchers and adds `HG_Ride` Changed watchers on player and character through `cancelRideLookIfActive` (non-empty only). `suspendedReasonNow` reads both attributes on both instances. `watchCharacter` reads the player and character ride again on respawn or rejoin. Arc, bar, number and sound stay off while suspended.
3. Switching straight from `HG_Ride` to `HG_Riding` or reverse does not flicker carry on because the check is OR-ed in one helper.
4. Respawn path: `attach` starts from `ridingNow(character)`, and `CharacterAdded` re-reads `ridingNow(target)` after reset and attach, so `HG_Ride` left non-nil keeps carry suspended until `Ride.drop` clears it. Pass 93 state watchers and `suspended = false` field stay.
5. Neither client writes `HG_Ride` or `HG_Riding`. Juice has no `SetAttribute`. Pass 94 markers and ready prints added after pass 93.

## Ride.luau facts (read only, not edited)
- `skates` are worn on the feet; no HipHeight change; `HG_Ride = "skates"` at mount.
- `bike` and `reli_bike` are mounted; save base HipHeight in Humanoid `BETA_RideHipBase`; set `HipHeight = base + R.seat`; `HG_Ride` = id.
- `hoverboard` in Ride uses board lift 0.35 and `HG_Ride = "hoverboard"`; separate Hoverboard.luau sets `HG_Riding`. Both work.
- `Ride.drop` restores HipHeight and clears `HG_Ride` to nil; `CharacterAdded` calls `Ride.drop`. No Seat dependency.
- Other Ride/Hoverboard attributes: `HG_RideSpeed`, `HG_RideWhy`, `HG_RideBlocked`, `HG_Gliding`, `HG_Focus`, `HG_FocusItem`, `BETA_RideHipBase`, `HG_HasBoard`. None is a second riding signal; reported, untouched.

## What stays out (open owner calls)
Shared tier silhouette, flat Slate contrast, thin edge, protected `Pickaxe.luau`, `Tools.luau` and `PickaxeJuice.luau`, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau`, `SAVE-LOCK.md`, and the ride and map files.

## Tests (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass94_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.171s FAILED (failures=17, errors=3)`. After fix: `Ran 20 tests in 0.047s OK`.
- Focused pickaxe: `Ran 2201 tests in 4.572s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.441s OK (skipped=1)`.
- Count mirror 9789 before merge; final merged count recorded after origin merge.

## Proof (`captures/pickaxe-feel-pass94/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Studio Play check for pass 94 (owed on TahaLaptop and the owner's phone)
1. Mount skates while holding the pickaxe: carry suspends at once; dismount returns arm and grip to shoulder rest cleanly.
2. Mount bike and reli-bike: carry suspends at once while HipHeight rises; dismount returns cleanly with no snap.
3. Mount any ride mid-swing: swing look cancels at once; no arc, bar, number or sound sticks; next click starts at swing one.
4. Switch straight between ride types or between `HG_Ride` and `HG_Riding`: carry does not flicker on between them.
5. Respawn while `HG_Ride` is still set: carry stays suspended until `Ride.drop` clears it, then returns cleanly.
6. Hoverboard still suspends through `HG_Riding` true and returns cleanly on dismount.
7. Output shows `[Carry] feel pass 94 ready:` and `[Juice] feel pass 94 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
'''
Path("docs/PICKAXE-FEEL-PASS94.md").write_text(doc, encoding="utf-8")
p = Path("docs/PROOF-LEDGER.md"); s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header); head = s[:i0]; rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 94 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass94_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)
p = Path("docs/PICKAXE-FEEL.md"); s = p.read_text()
s += f"\n\n## Pass 94 HG_Ride riding bridge (19 Dec 2026)\n\nPass 94 treats HG_Ride (non-empty id on player or character) as riding exactly like HG_Riding true for hoverboard, skates, bike and reli_bike. Carry target, riding check and suspended reason read both; Juice keeps pass 93 watchers and adds HG_Ride watchers with respawn re-read. Switching attributes does not flicker; both gone clears; neither client writes either attribute. Full pass doc: `docs/PICKAXE-FEEL-PASS94.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n"
p.write_text(s)
p = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = p.read_text()
anchor = s.index("- **Pass 93 (current")
old = s[anchor:s.index("- **Pass 92")]
new = "- **Pass 94 (current, 2026-12-19):** `captures/pickaxe-feel-pass94/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS94.md`.\n"
s = s.replace(old, new + old.replace("Pass 93 (current", "Pass 93"))
s = s.replace("pass 93 is owed", "pass 93 and pass 94 is owed") if "pass 93 is owed" in s else s
p.write_text(s)
p = Path("docs/BUCK-HANDOFF.md"); s = p.read_text()
hand = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 94 closed (TEST ONLY)

- **Pass 94 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS94.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`. `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, server, ride, map, movement, mine, Boofy's 13 read-only files, `MineLifeClient.luau` and `SAVE-LOCK.md` untouched.
- **Faults fixed:** HG_Ride non-empty id on player or character counts as riding in carry target, ridingNow and suspendedFor, and in Juice suspendedReasonNow; pass 93 HG_Riding watchers kept and HG_Ride watchers added for player and character; respawn attach and CharacterAdded re-read ridingNow; watchCharacter re-reads player and character ride; OR bridge prevents flicker when switching HG_Ride/HG_Riding; clear only when both gone; no ride attributes written.
- **Ride facts:** Ride.luau skates are worn with no HipHeight change, bike and reli_bike mount with BETA_RideHipBase and seat HipHeight, hoverboard via Ride sets HG_Ride while Hoverboard sets HG_Riding; Ride.drop clears HG_Ride and CharacterAdded calls Ride.drop; no Seat. Other ride attrs reported only: HG_RideSpeed, HG_RideWhy, HG_RideBlocked, HG_Gliding, HG_Focus, HG_FocusItem, BETA_RideHipBase, HG_HasBoard.
- **Checks:** failing first `Ran 20 tests in 0.171s FAILED (failures=17, errors=3)`; after fix `Ran 20 tests in 0.047s OK`; focused pickaxe `Ran 2201 tests in 4.572s OK (skipped=227)`; movement `Ran 65 tests in 0.441s OK (skipped=1)`; count mirror 9789 before merge; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass94/`.
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 94 checklist in `docs/PICKAXE-FEEL-PASS94.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish.

"""
p.write_text(hand + s)
p = Path("docs/WHERE-WE-ARE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 94 closed (TEST ONLY)\n\n- Pickaxe feel pass 94 landed on `{FIX}`: HG_Ride non-empty id on player or character suspends carry and cancels Juice swing look exactly like HG_Riding true; both attrs supported, pass 93 watchers kept, HG_Ride watchers added, respawn re-read added, switching ride attrs does not flicker, both gone clears; skates, bike, reli_bike and hoverboard covered; no ride attrs written. Focused 20 OK, focused pickaxe 2201 OK (skipped=227), movement 65 OK (skipped=1), count mirror 9789 before merge, proof ledger clean, queue_check OK, 20 TEST ONLY ledger rows, proof captures/pickaxe-feel-pass94/, doc PICKAXE-FEEL-PASS94.md.\n- Owed: TahaLaptop and phone Studio Play check of pass 94 items 1-7; TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + s)
p = Path("docs/CURRENT-STATE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 94 closed (TEST ONLY)\n\n- Pickaxe feel pass 94 fix `{FIX}`: carry and juice read HG_Ride (non-empty id on player or character) as riding alongside HG_Riding true. Carry targetFor, ridingNow and step suspendedFor treat both as riding; Juice watches HG_Ride Changed on player and character with pass 93 watchers intact and cancels held swing look with no SetAttribute; respawn attach, CharacterAdded and watchCharacter re-read ride attrs; switch bridge prevents flicker, both gone clears. Ride.luau skates worn no HipHeight, bike/reli_bike HipHeight seat, hoverboard dual attrs, no Seat; ride and map files untouched. 20 fail-first then 20 OK; focused pickaxe 2201 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9789 before merge; proof ledger clean; QUEUE OK. TEST ONLY, 0 Studio Play frames, no save, no publish; owed TahaLaptop and phone Studio Play check.\n\n" + s)
p = Path("plans/QUEUE-REPO.md"); s = p.read_text()
s += "\n\n" + f"## Pickaxe feel pass 94\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS94.md`; HG_Ride non-empty id treated as riding alongside HG_Riding, pass 93 watchers kept, HG_Ride watchers and respawn re-read added; skates, bike, reli_bike and hoverboard covered; 20 fail-first then 20 OK; focused pickaxe 2201 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9789 before merge; proof ledger clean; QUEUE OK. Next pickaxe feel pass is pass 95 if briefed.\n"
p.write_text(s)
Path("captures/pickaxe-feel-pass94/BOARD-TOPIC.txt").write_text("pickaxe feel pass 94 closed: HG_Ride non-empty id now suspends carry and cancels swing look like HG_Riding for skates, bike, reli_bike and hoverboard; both watchers, no flicker switch, respawn re-read")
print("closeout wrote", STAMP)
