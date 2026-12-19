# Pickaxe Feel Pass 95 - mid-swing interruptions (TEST ONLY)

Date: 2026-12-19 02:53 CST (Saturday). Fix commit `fac130d25`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.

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
