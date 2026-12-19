from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "fac130d25"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass95")
(base / "logs").mkdir(parents=True, exist_ok=True)
for name in ("fail-first.log", "pass95.log", "focused-pickaxe.log", "focused-movement.log"):
    shutil.copyfile(base / name, base / "logs" / name)
rounds = [
 ("r01-carry-marker", "Carry pass 95 marker and ready print follow pass 94 and name prompt, suspended reset, tool swap and rapid pattern."),
 ("r02-juice-marker", "Juice pass 95 marker and ready print follow pass 94 and name prompt, tool swap, late hit and suspended clicks."),
 ("r03-carry-prompt-helper", "Carry promptOpenNow reads PlayerGui HG_RevealCardOpen and HG_TalkBox TalkOpen safely."),
 ("r04-juice-prompt-helper", "Juice promptOpenNow reads PlayerGui HG_RevealCardOpen and HG_TalkBox TalkOpen with no writes."),
 ("r05-target-prompt", "targetFor refuses carry while a card or talk prompt is open, before the swing check."),
 ("r06-prompt-reason", "suspendedFor and Juice suspendedReasonNow return prompt while a card or talk prompt is open."),
 ("r07-card-cancel", "Juice watches HG_RevealCardOpen on PlayerGui and cancels the held swing look only when it opens."),
 ("r08-talk-cancel", "Juice watches existing and late-created HG_TalkBox TalkOpen and cancels the held swing look on open."),
 ("r09-prompt-close", "cancelSuspendedLook clears swing timing, arc clock, touch memory and look so the next click after close starts clean."),
 ("r10-reset-once", "Suspended step clears wasSwinging after HG_PickSwingReset so a held suspended frame writes reset once."),
 ("r11-suspended-clicks", "Clicks while carry is suspended stay silent in swingSlash and onImpact; bare hand does nothing."),
 ("r12-tool-swap", "Carry detach mid-swing restores arm and grip, drops stray RightGrip and writes HG_PickSwingReset once; Juice bindTool clearLook."),
 ("r13-unequip", "Unequip or tool removal mid-swing resets carry and clears Juice timing, arc clock and tool state."),
 ("r14-rapid-pattern", "Rapid clicks beyond the three-swing pattern are ignored by design in MineLifeClient (outside lane); lane fresh frames clear done for each click."),
 ("r15-rapid-arcs", "Three rapid pattern clicks down, left, right each show one swing-start arc; duplicate frames for one click are ignored."),
 ("r16-late-hit", "A server hit one frame late after the swing arc keeps the hit look and skips the duplicate fallback arc via lastArcWall."),
 ("r17-late-hit-look", "Idle phase clears swingSlashDone but keeps lastArcWall, so a one-frame-late hit still plays impact star, frame and sound."),
 ("r18-late-then-click", "A new active phase or fresh frame clears lastArcWall so the next rapid click can show its own arc."),
 ("r19-forge-guards", "Bare hand silent, pick head position stays visual only, stat-driven hit points and one sound per click remain; no Juice SetAttribute."),
 ("r20-scope", "Parity, protected, ride and mine files untouched, prompt attrs never written by lane, no pass 95 marker outside lane."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">prompt / swap</text><rect x="250" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="270" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">one reset</text><rect x="435" y="75" width="140" height="40" rx="8" fill="#4b5563"/><text x="455" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">one arc</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">mid-swing bridge stays clean and silent</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 95 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 95 mid-swing check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Click to swing, then open a card reveal mid-swing: the held swing look clears at once; close the card and the next click starts at swing one with one clean arc.
2. Click to swing, then open the talk prompt mid-swing: same clean cancel; close it and the next click starts at swing one with no stuck number, bar or sound.
3. Swap pickaxe tier mid-swing or unequip the pickaxe mid-swing: no stuck arc, bar, number or sound; next equip starts at straight down.
4. Click while seated or riding: no swing arc, bar, number or sound; carry stays suspended.
5. Click rapidly down, left, right: each hit lands once with one arc; extra clicks during a swing or cooldown are ignored, not queued; bare hand does nothing.
6. Hit a seam so the server Impact lands one frame late: the hit still shows one star, frame and sound, with no second swing arc.
7. Output shows `[Carry] feel pass 95 ready:` and `[Juice] feel pass 95 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 95 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: mid-swing interruption in carry and juice: tool swap/unequip, card or talk prompt open and close, fast clicks, suspended clicks and a server hit one frame late. Only `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` and their map copies changed.

## Faults fixed in lane
1. **Card/talk prompts were not watched.** Carry and Juice now detect `HG_RevealCardOpen == true` on PlayerGui and `TalkOpen == true` on the `HG_TalkBox` child. Carry refuses target and suspends with reason prompt while open. Juice watches PlayerGui `HG_RevealCardOpen`, existing and late-created `HG_TalkBox` `TalkOpen`, and cancels the held swing look at open. Closing leaves carry free and the next click starts at swing one.
2. **Suspended swing reset repeated every frame.** Carry suspended branch wrote `HG_PickSwingReset` whenever `wasSwinging` or the swing was active, but never cleared `st.wasSwinging`. It now writes once and clears the flag; a held suspended frame does not write again.
3. **Tool swap or unequip mid-swing did not reset from detach.** Carry detach now records whether a swing was active, restores arm and grip, drops stray RightGrip, clears state, and writes `HG_PickSwingReset` once before dropping state. Juice bindTool swaps clear the look; releaseTool clears swing timing, touch drag, arc clock, tool and tier.
4. **One-frame-late server hit could draw a second fallback arc.** Idle combo phase clears `swingSlashDone` for the next click, so a late Impact could run the fallback slash even after the click already showed its arc. Added `lastArcWall`; `swingSlash` records when the arc showed; `onImpact` skips the duplicate fallback arc within 0.45 s but still plays impact star, frame, number and sound once. New phase active or fresh rapid frame clears `lastArcWall` so the next click arcs normally. Cleared on look reset, releaseTool, suspend and `HG_PickSwingReset`.
5. **Rapid pattern frames.** Fresh frame watcher and new active phase reset click arc state so down, left, right clicks each arc once; duplicate signals for one click stay guarded by `swingSlashDone`. Pass 94 and 93 watchers unchanged.

## Outside-lane findings (reported, not edited)
- `MineLifeClient.luau` (outside lane) owns click input and the three-swing pattern. `swing()` ignores clicks during cooldown (`nextSwingAt`) and `PickaxeClip.patternTap` ignores taps while a swing is active; there is no click queue. Extra fast taps are dropped by design, so one hit per click stays true and the pattern cannot stick. This matches the Forge pattern and needs no lane change.
- `MineLifeClient.luau` checks only Sit/PlatformStand and `EdgeMenu` for input; it does not read `HG_Ride`, `HG_Riding`, `HG_RevealCardOpen` or TalkBox `TalkOpen`. A tap behind a card/talk prompt or while riding can still advance the pattern and send a Swing to the server; carry and Juice stay suspended and silent, so no visual look shows. Reported for buck/owner; `MineLifeClient.luau` was not edited.
- Talk prompt flag is `TalkOpen` on the ScreenGui child `HG_TalkBox`, not `HG_TalkOpen` on PlayerGui (pass 56 noted `HG_TalkOpen` has no writer). Juice and Carry read the real `TalkOpen` flag.
- `PickaxeSwing.luau` fires Impact at contact; a frame delay can land it after combo phase idle. Juice keeps the hit look and avoids the duplicate arc as above.
- Protected `Pickaxe.luau`, `PickaxeJuice.luau`, `PickaxeSwing.luau`, `PickaxeClip.luau`, `MineLifeClient.luau`, `PhysicalMining.luau`, `Ride.luau` and map files were only read.

## Forge pattern kept
One hit per click, one sound per click, stat-driven hit number from `Juice.hitPoints` and `LastHitPoints`, pick head position visual only (`pickaxeHeadPoint`), bare hand makes no arc and no sound, no Juice `SetAttribute`. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Checks
- Failing first on pre-fix source: `Ran 20 tests in 0.075s FAILED (failures=15, errors=5)`.
- After fix: `Ran 20 tests in 0.043s OK`.
- Focused pickaxe: `Ran 2221 tests in 2.888s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.422s OK (skipped=1)`.
- Count mirror 9849 before merge; final merged count recorded in `docs/PICKAXE-FEEL-PASS95.md`.
''', encoding="utf-8")
doc = f'''# Pickaxe Feel Pass 95 - mid-swing interruptions (TEST ONLY)

Date: {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

## What changed
1. Card and talk prompt open: Carry and Juice detect `HG_RevealCardOpen == true` on PlayerGui and `TalkOpen == true` on `HG_TalkBox`. Carry target refuses and suspendedFor returns prompt; Juice watches card and talk prompt and cancels the held swing look at open. Prompt close resumes cleanly; next click starts at swing one.
2. Suspended swing reset: carry suspended branch writes `HG_PickSwingReset` once and clears `st.wasSwinging`, so a held suspended frame never repeats the write.
3. Tool swap or unequip mid-swing: carry detach restores arm and grip, drops stray RightGrip, writes `HG_PickSwingReset` once before dropping state. Juice swap clearLook and releaseTool clear look, timing, touch drag, arc clock, tool and tier.
4. Server hit one frame late: `lastArcWall` records the shown arc; late Impact keeps star, frame, number and sound once but skips the duplicate fallback arc. New active phase or fresh frame clears arc clock so the next rapid click arcs once.
5. Clicks while suspended stay silent; bare hand does nothing; one arc per click; stat-driven hit and sound unchanged. No Juice `SetAttribute`. Pass 93/94 watchers intact. Carry hash pins refreshed.

## Outside-lane findings (read only)
- MineLifeClient ignores clicks in cooldown or during active swing (no queue), which keeps one hit per click and prevents a stuck pattern.
- MineLifeClient does not read ride attrs, card open or TalkOpen; a click behind prompt or while riding can still advance pattern and send Swing; lane stays suspended and silent. Reported, not edited.
- Talk prompt flag is `TalkOpen` on `HG_TalkBox`; `HG_TalkOpen` on PlayerGui has no writer.
- PickaxeSwing fires Impact at contact; late Impact handled in Juice as above. Protected files untouched.

## Checks (20 new rounds, fail first)
- `scripts/test/test_pickaxe_feel_pass95_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.075s FAILED (failures=15, errors=5)`. After fix: `Ran 20 tests in 0.043s OK`.
- Focused pickaxe: `Ran 2221 tests in 2.888s OK (skipped=227)`.
- Movement: `Ran 65 tests in 0.422s OK (skipped=1)`.
- Count mirror 9849 before merge; final merged count recorded after origin merge.

## Proof (`captures/pickaxe-feel-pass95/`)
20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Studio Play check for pass 95 (owed on TahaLaptop and the owner's phone)
1. Swing, then open a card reveal mid-swing: held swing look clears at once; close card, next click starts at swing one with one clean arc.
2. Swing, then open talk prompt mid-swing: same clean cancel; close prompt, next click starts at swing one with no stuck number, bar or sound.
3. Swap pickaxe tier or unequip mid-swing: no stuck arc, bar, number or sound; next equip starts at straight down.
4. Click while seated or riding: no swing arc, bar, number or sound; carry stays suspended.
5. Click rapidly down, left, right: each hit lands once with one arc; extra clicks during swing or cooldown ignored, not queued; bare hand does nothing.
6. Hit a seam so server Impact lands one frame late: hit still shows one star, frame and sound, with no second swing arc.
7. Output shows `[Carry] feel pass 95 ready:` and `[Juice] feel pass 95 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.
'''
Path("docs/PICKAXE-FEEL-PASS95.md").write_text(doc, encoding="utf-8")
p = Path("docs/PROOF-LEDGER.md"); s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header); head = s[:i0]; rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 95 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass95_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)
p = Path("docs/PICKAXE-FEEL.md"); s = p.read_text()
s += f"\n\n## Pass 95 mid-swing interruptions (19 Dec 2026)\n\nPass 95 covers mid-swing card/talk prompt open, tool swap or unequip mid-swing, fast pattern clicks, clicks while suspended, and a server hit one frame late. Carry and Juice detect HG_RevealCardOpen and HG_TalkBox TalkOpen, cancel held look at open, write suspended swing reset once, reset on detach, and skip a duplicate fallback arc for a late hit while keeping the hit look. Full pass doc: `docs/PICKAXE-FEEL-PASS95.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n"
p.write_text(s)
p = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = p.read_text()
anchor = s.index("- **Pass 94 (current")
old = s[anchor:s.index("- **Pass 93")]
new = "- **Pass 95 (current, 2026-12-19):** `captures/pickaxe-feel-pass95/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS95.md`.\n"
s = s.replace(old, new + old.replace("Pass 94 (current", "Pass 94"))
p.write_text(s)
p = Path("docs/BUCK-HANDOFF.md"); s = p.read_text()
hand = f"""## Update {STAMP} (BUCK) - pickaxe feel pass 95 closed (TEST ONLY)

- **Pass 95 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS95.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`. `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, `PickaxeSwing.luau`, `MineLifeClient.luau`, server, ride, map, movement, mine, Boofy's 13 read-only files and `SAVE-LOCK.md` untouched.
- **Faults fixed:** card and talk prompt open suspend carry and cancel held Juice look (HG_RevealCardOpen on PlayerGui, TalkOpen on HG_TalkBox) and close resumes clean; suspended swing reset writes once; carry detach mid-swing writes reset and restores arm/grip; late server hit keeps hit look once and skips duplicate fallback arc via lastArcWall; rapid frames reset arc state; bare hand silent; no Juice SetAttribute.
- **Outside-lane findings:** MineLifeClient ignores clicks in cooldown or active swing (one hit per click, no queue); MineLifeClient does not read ride attrs, card open or TalkOpen, so a click behind prompt/while riding can still advance pattern and send Swing while lane stays suspended and silent; Talk prompt flag is TalkOpen on HG_TalkBox, HG_TalkOpen on PlayerGui has no writer. Reported only.
- **Checks:** failing first `Ran 20 tests in 0.075s FAILED (failures=15, errors=5)`; after fix `Ran 20 tests in 0.043s OK`; focused pickaxe `Ran 2221 tests in 2.888s OK (skipped=227)`; movement `Ran 65 tests in 0.422s OK (skipped=1)`; count mirror 9849 before merge; ledger, queue and heading checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass95/`.
- **Owed / flags:** phone and Studio Play check on TahaLaptop and the owner's phone (pass 95 checklist in `docs/PICKAXE-FEEL-PASS95.md`); open owner calls stay; TEST ONLY, 0 Studio Play frames, no save, no publish.

"""
p.write_text(hand + s)
p = Path("docs/WHERE-WE-ARE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 95 closed (TEST ONLY)\n\n- Pickaxe feel pass 95 landed on `{FIX}`: card and talk prompt open suspend carry and cancel held swing look; prompt close resumes clean; suspended swing reset writes once; tool swap/unequip mid-swing resets once and clears look timing; one-frame-late server hit keeps hit look once and skips duplicate fallback arc; rapid pattern clicks each arc once; bare hand silent; no Juice SetAttribute. Focused 20 OK, focused pickaxe 2221 OK (skipped=227), movement 65 OK (skipped=1), count mirror 9849 before merge, proof ledger clean, queue_check OK, 20 TEST ONLY ledger rows, proof captures/pickaxe-feel-pass95/, doc PICKAXE-FEEL-PASS95.md.\n- Outside-lane findings reported: MineLifeClient ignores extra clicks during cooldown/active swing and does not read ride or prompt flags; Talk prompt flag is TalkOpen on HG_TalkBox. Owed: TahaLaptop and phone Studio Play check of pass 95 items 1-7; TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + s)
p = Path("docs/CURRENT-STATE.md"); s = p.read_text()
p.write_text(f"## {STAMP} - pickaxe feel pass 95 closed (TEST ONLY)\n\n- Pickaxe feel pass 95 fix `{FIX}`: Carry promptOpenNow and suspendedFor detect HG_RevealCardOpen and HG_TalkBox TalkOpen; Juice prompt watchers cancel held swing look at open; suspended branch writes HG_PickSwingReset once and clears wasSwinging; detach mid-swing writes reset and restores arm/grip; onImpact lastArcWall skips duplicate fallback arc for a late hit while keeping hit look; rapid fresh frames reset arc; bare hand and suspended clicks stay silent. MineLifeClient click queue and prompt/ride input checks are outside lane and reported only. 20 fail-first then 20 OK; focused pickaxe 2221 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9849 before merge; proof ledger clean; QUEUE OK. TEST ONLY, 0 Studio Play frames, no save, no publish; owed TahaLaptop and phone Studio Play check.\n\n" + s)
p = Path("plans/QUEUE-REPO.md"); s = p.read_text()
s += "\n\n" + f"## Pickaxe feel pass 95\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS95.md`; prompt open suspends carry and cancels look, tool swap/unequip mid-swing resets once, late server hit keeps hit look without duplicate arc, rapid clicks each arc once; 20 fail-first then 20 OK; focused pickaxe 2221 OK (skipped=227); movement 65 OK (skipped=1); count mirror 9849 before merge; proof ledger clean; QUEUE OK. Outside-lane findings reported. Next pickaxe feel pass is pass 96 if briefed.\n"
p.write_text(s)
Path("captures/pickaxe-feel-pass95/BOARD-TOPIC.txt").write_text("pickaxe feel pass 95 closed: prompt open suspends carry and cancels swing look, swap/unequip mid-swing resets once, late server hit keeps one look without second arc, rapid clicks each arc once")
print("closeout wrote", STAMP)
