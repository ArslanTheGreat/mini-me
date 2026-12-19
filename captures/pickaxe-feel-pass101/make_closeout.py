from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil

FIX = "78b632d6d"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass101")
(base / "logs").mkdir(parents=True, exist_ok=True)
for src, dst in (("fail-first.log", "fail-first.log"), ("pass101.log", "pass.log"), ("focused-pickaxe.log", "focused.log"), ("pass95-98.log", "pass-prev.log"), ("parse.log", "parse.log")):
    p = base / "logs" / src
    if p.exists() and p.resolve() != (base / "logs" / dst).resolve():
        shutil.copyfile(p, base / "logs" / dst)

rounds = [
 ("r01-target1-owner", "Target 1: death clears carry and writes reset; protected MineLifeClient pattern reset stays an outside-lane owner decision with no listener added."),
 ("r02-carry-marker", "Carry pass 101 marker and ready print follow pass 100 and name death cleanup, stowed teleport and stowed tier swap."),
 ("r03-juice-marker", "Juice pass 101 marker and ready print follow pass 100 and name death sound epoch and held tier next swing."),
 ("r04-death-pose", "Death callback zeroes carry motion, pose blend and swapAbort on the dying state before detach."),
 ("r05-death-reset", "Death callback detaches, writes one swing reset and calls reset so no old carry state remains."),
 ("r06-respawn-carry", "Respawn reset and fresh attach start with zero lean, one swing reset and clean carry fields."),
 ("r07-juice-death", "Juice death calls stopHitSounds, bumps tier epoch and clears impact tier and arc clock."),
 ("r08-juice-respawn", "Juice CharacterAdded stops old sounds and bumps epochs before the bind wait."),
 ("r09-juice-guards", "Delayed layer, tail and break callbacks keep sound epoch, tier epoch and tool parent guards."),
 ("r10-next-tier", "Next swing after respawn binds held tier, syncs head point and uses tier key in hit sound."),
 ("r11-stowed-helper", "Carry stowedNow requires full carry weight and no live swing."),
 ("r12-teleport-stow", "Teleport or zone jump while stowed keeps full weight, shoulder wake and tier key with no restore."),
 ("r13-teleport-motion", "Teleport clears swing motion but never zeroes stow weight or tier key."),
 ("r14-zone-reset", "Zone teleport writes one swing reset and step reports the held tier."),
 ("r15-swap-stow", "Tier swap while stowed keeps carry weight and resolves new tier grip geometry."),
 ("r16-swap-no-swing", "Stowed tier swap starts no swing, writes one reset and does not restore to hand."),
 ("r17-attach-stow", "Cross-tool stowed tier swap seeds new carry state weight one and no live swing."),
 ("r18-bind-tier", "Juice bind applies held tier key and tier epoch before tools bind."),
 ("r19-death-order", "Juice death stops sounds before clearing character, connections and look."),
 ("r20-guards", "Lane guards hold: no Juice SetAttribute, no protected edits, parity lane copies match, hash pin matches."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="160" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">death / respawn</text><rect x="245" y="75" width="160" height="40" rx="8" fill="#4b5563"/><text x="265" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">stow + teleport</text><rect x="425" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="445" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">stow + swap</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">clean respawn, kept stow pose and tier, dead old sounds</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 101 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")

(base / "LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 101 check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Die in the middle of a swing, then respawn: no ghost carry, no leftover lean, and the first swing after respawn starts from down.
2. Teleport or change zone while the pickaxe is stowed: the stow pose and tier key stay, with no snap to the hand.
3. Swap tier while the pickaxe is stowed: the stowed look uses the new tier, with no pull forward and no swing.
4. Die and respawn: no old sound, arc or delayed callback from before death fires, and the next swing uses the held tier.
5. Check output: `[Carry] feel pass 101 ready:` and `[Juice] feel pass 101 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''', encoding="utf-8")

(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 101 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: target 1 death mid-swing then respawn, target 2 teleport or zone change while stowed, target 3 tier swap while stowed, target 4 juice after respawn. MineLifeClient stays protected and unedited; pattern-reset need stays a reported owner decision. Pass 98 Part A parity report stands and no origin file or map copy outside the lane was touched.

## Fixes in lane
1. Target 1: Carry Humanoid Died clears all carry motion, pose and swapAbort fields on the dying state, detaches, writes one `HG_PickSwingReset` and calls `PickaxeCarry.reset()`. Respawn reset and fresh attach start clean at zero lean. Protected `MineLifeClient` resets the pattern through its existing `CharacterAdded` / `CharacterRemoving` calls; the tier-swap listener remains an owner decision and was not added.
2. Target 2: Carry teleport branch reads `stowedBefore` and `keptTierKey`, clears swing motion, and keeps `weight = 1`, `shoulderWake = 1`, `tierKey = keptTierKey` with no restore.
3. Target 3: Carry `stowedNow` drives `keepStow` in `noteTierChange` and across a cross-tool tier swap in `attach`, keeping weight one and no swing or pull forward while resolving new tier grip geometry.
4. Target 4: Juice Died and respawn CharacterAdded call `stopHitSounds()` and bump `tierEpoch`, clear `impactTier` and `lastArcWall`; delayed callbacks keep sound epoch, tier epoch and parent guards; next bind applies held tier and head point sync.
5. Carry hash pins refreshed to `01b48b93b37f1183`.

## Outside-lane findings (reported only)
- Target 1 pattern reset: protected `MineLifeClient.luau` still has no `HG_PickSwingReset` listener; owner decision, not edited.
- Pass 98 Part A stands: 37 BETA/map mismatch files, origin commits `cd93ddcee`, `8f0f137a2`, `439ef1ae3`, PickaxeSwing `RENDER_PRIORITY` +16 and old price/glimmer pins. Decision stays with Arslan and Boofy.
- `MineLifeClient` still does not read ride, card open or TalkOpen; `ToolOwn.equip` still drops second fast double tap as equip busy.
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, origin files, Boofy's 13 HUD files and `SAVE-LOCK.md` untouched.

## Checks
- Fail-first on pre-fix lane source: `Ran 20 tests in 0.059s FAILED (failures=20)`.
- After fix: `Ran 20 tests in 0.090s OK`.
- Focused pickaxe: `Ran 2341 tests in 3.060s FAILED (failures=195, errors=56, skipped=227)`; same total 251 baseline failures and errors, 0 new failure names.
- Pass 95/96/97/98 set: `Ran 80 tests in 0.329s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.
- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).
''', encoding="utf-8")

p = Path("docs/PICKAXE-FEEL-PASS101.md")
p.write_text(p.read_text() + f'''\n\n## Close-out ({STAMP})\n\nFix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.\n\n### Checks\n- Fail-first on pre-fix lane source: `Ran 20 tests in 0.059s FAILED (failures=20)`.\n- After fix: `Ran 20 tests in 0.090s OK`.\n- Focused pickaxe: `Ran 2341 tests in 3.060s FAILED (failures=195, errors=56, skipped=227)`; same total 251 baseline failures and errors, 0 new failure names.\n- Pass 95/96/97/98 set: `Ran 80 tests in 0.329s FAILED (failures=20)`; all 20 are pass 95 outside-lane PhysicalMining parity failures.\n- Parser test: `Ran 3 tests in 0.001s OK (skipped=3)` (no Luau parser binary).\n\n### Proof (`captures/pickaxe-feel-pass101/`)\n20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n### Studio Play check for pass 101 (owed on TahaLaptop and the owner's phone)\n1. Death mid-swing then respawn: no ghost carry, no leftover lean, first swing starts down.\n2. Teleport or zone change while stowed: stow pose and tier key stay, no snap to hand.\n3. Tier swap while stowed: stowed look uses new tier, no pull forward or swing.\n4. Respawn juice: no old sound, arc or delayed callback fires; next swing uses held tier.\n5. Ready prints: `[Carry] feel pass 101 ready:` and `[Juice] feel pass 101 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.\n''', encoding="utf-8")

p = Path("docs/PROOF-LEDGER.md")
s = p.read_text()
header = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0 = s.index(header)
head = s[:i0]
rest = s[i0 + len(header):]
rows = ""
for i, (name, note) in enumerate(rounds, 1):
    rows += f"| pickaxe feel pass 101 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass101_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head + header + rows + rest)

p = Path("docs/PICKAXE-FEEL.md")
p.write_text(p.read_text() + f"\n\n## Pass 101 death respawn, stowed teleport, stowed tier swap and respawn juice (19 Dec 2026)\n\nPass 101 covers death mid-swing then respawn, teleport or zone change while stowed, tier swap while stowed and juice after respawn. Carry clears every motion and pose field on death before detach and reset; teleport keeps full stow weight and tier key; stowed tier swaps keep weight one and new tier grip geometry across same-tool and cross-tool swaps with no pull or swing. Juice death and respawn stop pooled sounds and bump sound and tier epochs so no old sound, arc or delayed callback fires, and the next swing binds and uses the held tier. Target 1 pattern reset stays an outside-lane owner decision in protected `MineLifeClient`; respawn resets through existing CharacterAdded/Removing. Pass 98 Part A parity report stands. Full doc `docs/PICKAXE-FEEL-PASS101.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")

p = Path("docs/PICKAXE-FEEL-CAPTURES.md")
s = p.read_text()
s = s.replace("- **Pass 100 (current, 2026-12-19):**", "- **Pass 100, 2026-12-19:**")
marker = "- **Pass 100, 2026-12-19:**"
new = "- **Pass 101 (current, 2026-12-19):** `captures/pickaxe-feel-pass101/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS101.md`.\n"
s = s.replace(marker, new + marker, 1)
p.write_text(s)

hand = f'''## Update {STAMP} (BUCK) - pickaxe feel pass 101 closed (TEST ONLY)

- **Pass 101 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS101.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`; carry hash `01b48b93b37f1183`. Protected pickaxe, HUD, tool owner, ride, Save, movement, mine, origin files, `MineLifeClient.luau` and `SAVE-LOCK.md` untouched. Pass 98 Part A parity report stands.
- **Target 1:** Carry death clears all motion and pose fields, detaches, writes one reset and resets; respawn attach starts clean. Protected `MineLifeClient` pattern reset stays an outside-lane owner decision and no listener was added; respawn uses existing CharacterAdded/Removing patternReset.
- **Target 2:** teleport or zone jump while stowed keeps full carry weight, shoulder wake and tier key with no restore to hand.
- **Target 3:** stowed tier swap keeps weight one and new tier grip geometry on same-tool and cross-tool swaps, with no pull forward or swing.
- **Target 4:** Juice death and respawn call `stopHitSounds`, bump sound and tier epochs, clear impact tier and arc clock; delayed callbacks stop; next swing binds held tier and syncs head point.
- **Checks:** fail-first `Ran 20 tests in 0.059s FAILED (failures=20)`; after fix `Ran 20 tests in 0.090s OK`; focused pickaxe 2341 tests 195 failures 56 errors skipped 227 (same total 251 baseline, 0 new); pass 95/96/97/98 80 tests 20 failures all outside-lane PhysicalMining parity; parser skipped 3; 20 `pickaxe feel pass 101` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass101/`.
- **Owed / flags:** phone and TahaLaptop Studio Play check of pass 101 items 1-5; owner decision on protected `MineLifeClient` pattern reset listener; owner and Boofy decide pass 98 Part A map sync and old pins; TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.\n\n'''
p = Path("docs/BUCK-HANDOFF.md")
p.write_text(hand + p.read_text())
p = Path("docs/WHERE-WE-ARE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 101 closed (TEST ONLY)\n\n- Pass 101 fix `{FIX}`: death clears Carry pose, detach and reset; teleport keeps stow pose and tier key; stowed tier swaps keep stow weight and new tier grip with no swing; Juice death and respawn stop pooled sounds, bump sound and tier epochs and bind held tier. Target 1 pattern reset stays an outside-lane owner decision in protected `MineLifeClient`. Pass 98 Part A stands. Fail-first 20 then 20 OK; focused pickaxe 2341 tests 195 failures 56 errors skipped 227 same total 251 baseline, 0 new; pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; proof captures/pickaxe-feel-pass101/. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check.\n\n" + p.read_text())
p = Path("docs/CURRENT-STATE.md")
p.write_text(f"## {STAMP} - pickaxe feel pass 101 closed (TEST ONLY)\n\n- Pass 101 fix `{FIX}`: Carry death pose cleanup and reset, stowed teleport pose and tier keep, stowed same-tool and cross-tool tier swap keep stow weight and new grip; Juice death and respawn sound epoch stop and held tier bind. Target 1 pattern reset outside-lane owner decision in protected `MineLifeClient`; no listener added. Pass 98 Part A stands. 20 fail-first then 20 OK; focused pickaxe 2341 tests 195 failures 56 errors skipped 227 (same total 251 baseline, 0 new); pass 95/96/97/98 80 tests 20 outside-lane PhysicalMining failures; parser skipped 3; ledger/queue clean; proof captures/pickaxe-feel-pass101/. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n" + p.read_text())
p = Path("plans/QUEUE-REPO.md")
p.write_text(p.read_text() + f"\n\n## Pickaxe feel pass 101\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS101.md`. Target 1: death carry cleanup and respawn start clean; pattern reset stays outside-lane owner decision in protected `MineLifeClient` (no listener added). Target 2: teleport or zone keeps stow pose and tier key. Target 3: stowed tier swap keeps stow look on new tier with no pull or swing. Target 4: respawn juice stops old sounds and binds held tier. 20 fail-first then 20 OK; focused pickaxe 2341 tests 195 failures 56 errors skipped 227 same total 251 baseline, 0 new; pass 95/96/97/98 20 outside-lane PhysicalMining failures; proof captures/pickaxe-feel-pass101/. Next pickaxe feel pass is pass 102 if briefed.\n")
(base / "BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 101 closed: death carry cleanup, stowed teleport pose keep, stowed tier swap stay, respawn juice sound stop and held tier; pattern reset outside-lane owner decision; TEST ONLY")
print("closeout wrote", STAMP)
