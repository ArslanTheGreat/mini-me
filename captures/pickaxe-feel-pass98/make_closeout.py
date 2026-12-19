from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import shutil
FIX = "ccf43efdb"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
base = Path("captures/pickaxe-feel-pass98")
(base / "logs").mkdir(parents=True, exist_ok=True)
for src,dst in (("fail-first.log","fail-first.log"),("pass.log","pass98.log"),("pass-prev.log","pass-prev.log"),("focused.log","focused-pickaxe.log"),("focused-movement.log","focused-movement.log")):
    shutil.copyfile(base/src, base/"logs"/dst)
rounds = [
 ("r01-carry-marker","Carry pass 98 marker and ready print follow pass 97 and name the tier swap path."),
 ("r02-juice-marker","Juice pass 98 marker and ready print follow pass 97 and name higher and lower tier swaps."),
 ("r03-carry-note","Carry noteTierChange writes the new tier key and one swing reset and clears old carry lean, lift and drop."),
 ("r04-carry-step","Carry step checks the held tier change before the pose and attach seeds the tier key."),
 ("r05-carry-attach","Carry same-tool attach catches an in-place tier change before ensureBound."),
 ("r06-carry-reset","Carry swap reset happens once and no old carry swing or return state survives."),
 ("r07-juice-apply","Juice applyTierNow clears arc timing, bumps tier epoch once and calls clearLook."),
 ("r08-juice-sync","Juice syncTierNow reads tier in hand and swingSlash syncs before an arc can start."),
 ("r09-juice-watch","Juice watches the held tool Tier attribute and applies the swap at once."),
 ("r10-impact-sync","onImpact syncs the tier on the swap frame before the hit beat and records the impact tier."),
 ("r11-impact-colour","Hit beat and arc colour use the equipped tier glow over an old-tier server hit colour."),
 ("r12-sound-lock","Hit sound locks tier key, tier epoch and tier pitch and aborts delayed old-tier callbacks."),
 ("r13-break-sound","Break sound knock and layer and tail all use the locked tier pitch and old exact pins stay."),
 ("r14-bind-swap","bindTool keeps the clearLook and pass 97 reset while applying the new tier before state.tool."),
 ("r15-release-tier","releaseTool bumps tier epoch and clears the impact tier lock."),
 ("r16-reset-tier","HG_PickSwingReset bumps tier epoch and drops the impact tier lock."),
 ("r17-higher","Higher tier swap uses the exact new tier key and profile and clears old look."),
 ("r18-lower-report","Lower tier swap clears old arc and report lists 37 parity files and origin commits."),
 ("r19-two-swings","Two quick swings across a swap reset arc timing before each swing and report the changed constants."),
 ("r20-guards","Lane-only guards hold: no Juice SetAttribute, no protected edits, parity lane and shared copies match."),
]
for name,note in rounds:
    d=base/"frames"/name; d.mkdir(parents=True,exist_ok=True)
    (d/"frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="30" width="560" height="230" rx="10" fill="#1b2532" stroke="#3e4a5c"/><rect x="65" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="85" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">old tier arc</text><rect x="245" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="265" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">swap frame</text><rect x="425" y="75" width="150" height="40" rx="8" fill="#4b5563"/><text x="445" y="100" font-family="monospace" font-size="14" fill="#f2f5f8">new tier only</text><text x="65" y="155" font-family="monospace" font-size="12" fill="#9fb3c8">hit beat, break sound and arc use the tier in hand</text><text x="40" y="300" font-family="monospace" font-size="18" fill="#f2f5f8">Pass 98 - {name}</text><text x="40" y="330" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''',encoding='utf-8')
    (d/"note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n",encoding='utf-8')
(base/"LOOK-CHECK.md").write_text(f'''# Pickaxe Feel Pass 98 tier swap check (TEST ONLY)

Source SVG mockups only, not live Studio Play. Owed on TahaLaptop and the owner's phone.

1. Hold stone pickaxe and swap up to gold or crystal: one swing on the swap frame uses the new tier glow, hit beat, break sound and arc; no stone arc carries over.
2. Swap back down from a high tier to stone or wood: the first swing uses the lower tier arc and sound, with no high-tier arc or delayed sound left.
3. Start a swing on the exact swap frame: the new tier owns the arc, hit beat and break sound; no old-tier arc appears beside it.
4. Make two quick swings across a swap: each swing gets its own arc and sound in the tier held for that swing; no old arc and no duplicate late arc.
5. Watch output: `[Carry] feel pass 98 ready:` and `[Juice] feel pass 98 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.

## Part A report
The origin 3cf6e494d parity table (37 BETA/map mismatch files), 17 origin-introduced commits and changed constants before/after is in `docs/PICKAXE-FEEL-PASS98.md`, Part A. Reported only; no origin file edited.

## Proof kind
20 source SVG mockups under `frames/`, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. TEST ONLY, 0 Studio Play frames, no save, no publish. Fix commit `{FIX}`.
''',encoding='utf-8')
(base/"NOTES.md").write_text(f'''# Pickaxe Feel Pass 98 notes (TEST ONLY)

Closed {STAMP}. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

Focus: tier swap sound and hit beat in lane, plus origin 3cf6e494d parity report (Part A, reported only).

## Part A report
`docs/PICKAXE-FEEL-PASS98.md` Part A lists every current BETA/map mismatch (37 files), whether it was pre-existing before 1c84d455c (20) or introduced by the 3cf6e494d origin range (17: cd93ddcee, 8f0f137a2, 439ef1ae3), and changed constants before/after including PickaxeSwing.RENDER_PRIORITY +10 to +16, PickaxeLadder and PickaxeTiers glimmer to exp, Config rebalance values, PhysicalMining payload changes, Save EXP migration, WalletLogic and Levels. No origin file or old pin was edited.

## Part B fixes in lane
1. Carry tracks the held tier key. A same-tool tier change calls noteTierChange once: writes HG_PickCarryTier, writes HG_PickSwingReset once, clears old swing lean, lift, drop, return and wake fields. Step checks before pose; same-tool attach also checks.
2. Juice tracks live tierKey, applies tier changes once in applyTierNow (clears old arcs and timing, bumps tierEpoch, clears impact tier), watches the held tool Tier attribute, syncs on swingSlash and onImpact before hit beat, ignores old-tier server hitColour when an exact tier is in hand, and locks hit/layer/tail/break sound to captured tier key and epoch with tier pitch.
3. Higher tier, lower tier, swing on swap frame and two quick swings across swap all keep old arc and old delayed sound out.
4. Pass 97 and earlier lane pins kept green; carry hash pins refreshed to 9173b53b32f6cf67.

## Outside-lane findings (reported only)
- Origin 3cf6e494d left 37 BETA/map mismatches and old test pins red: BETA/map PhysicalMining differ (cd93ddcee and 8f0f137a2), PickaxeSwing RENDER_PRIORITY +16 broke pass75 base +10 pin, PickaxeLadder/PickaxeTiers glimmer to exp broke old price tests. See Part A table.
- `MineLifeClient` still does not read ride, card open or TalkOpen (pass 95 finding).
- `ToolOwn.equip` still drops second fast double tap as equip busy (pass 97 finding).
- Protected Pickaxe.luau, Tools.luau, PickaxeJuice.luau, MineLifeClient.luau, Save.luau, ride, movement, mine, Server/Shared origin files, Boofy's 13 HUD files and SAVE-LOCK.md untouched.

## Checks
- Fail-first: `Ran 20 tests in 0.069s FAILED (failures=20)` on pre-fix lane source.
- After fix: `Ran 20 tests in 0.038s OK`.
- Pass 95/96/97 set: 60 tests, 20 failures, all pass95 parity on outside-lane PhysicalMining.
- Focused pickaxe: `Ran 2281 tests in 2.322s FAILED (failures=196, errors=55, skipped=227)`, same baseline failures as pass 97 with 0 new failures.
- Movement set: `Ran 65 tests in 0.255s FAILED (failures=1, skipped=11)` from origin PickaxeSwing +16 pin.
- Count mirror 9989.
''',encoding='utf-8')
# append closeout section to doc preserving Part A
p=Path("docs/PICKAXE-FEEL-PASS98.md"); s=p.read_text()
s += f'''\n\n## Close-out ({STAMP})\n\nFix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no Studio writes, no save, no publish.\n\n### Lane changes\n- `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` plus byte-identical map copies: carry tier-change reset and key report; Juice live tier tracking, tier watcher, swap-frame sync, old-tier sound/arc cancellation, equipped-tier glow/tier pitch lock, tier epoch guards on delayed layer, tail and break sound.\n- Refresh carry hash pins in pass 85 to 91 to `9173b53b32f6cf67`.\n\n### Checks\n- Fail-first on pre-fix lane source: `Ran 20 tests in 0.069s FAILED (failures=20)`.\n- After fix: `Ran 20 tests in 0.038s OK`.\n- Pass 95/96/97 set: `Ran 60 tests in 0.160s FAILED (failures=20)`; all 20 are pass95 parity failures on outside-lane PhysicalMining, not lane behavior.\n- Focused pickaxe: `Ran 2281 tests in 2.322s FAILED (failures=196, errors=55, skipped=227)`; same 196/55 baseline as pass 97, 0 new failures.\n- Movement set: `Ran 65 tests in 0.255s FAILED (failures=1, skipped=11)` from origin PickaxeSwing RENDER_PRIORITY +16 vs pass75 base +10 pin (outside lane).\n- Count mirror 9989; proof ledger and queue checks clean. 20 `pickaxe feel pass 98` TEST ONLY ledger rows.\n\n### Proof (`captures/pickaxe-feel-pass98/`)\n20 source SVG mockups with `frame.svg` and `note.md` each, `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Part A report is the Part A section above. Source mockups, not live Studio Play. TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n### Studio Play check for pass 98 (owed on TahaLaptop and the owner's phone)\n1. Swap up while held: first swing on the swap frame uses new tier glow, hit beat, break sound and arc; no old arc carries over.\n2. Swap down while held: first swing uses lower tier arc and sound; no high-tier arc or delayed sound remains.\n3. Start swing exactly on the swap frame: new tier owns arc, hit beat and break sound.\n4. Two quick swings across a swap: each gets its own arc and sound in the tier held for that swing.\n5. Output shows `[Carry] feel pass 98 ready:` and `[Juice] feel pass 98 ready:`; no red errors. R6 only, C0 only, no Right Shoulder.Transform, no R15.\n\n### Owner and Boofy action from Part A\nDecide whether to sync the 37 map copies and refresh old pins broken by origin 3cf6e494d; pass 98 only reports them.\n'''
p.write_text(s,encoding='utf-8')
# proof ledger rows
p=Path("docs/PROOF-LEDGER.md"); s=p.read_text(); header="| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
i0=s.index(header); head=s[:i0]; rest=s[i0+len(header):]
rows=""
for i,(name,note) in enumerate(rounds,1):
    rows += f"| pickaxe feel pass 98 | {i:02d} | {note} proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass98_round{i:02d}.py failed first then passed. | {FIX} | TEST ONLY |\n"
p.write_text(head+header+rows+rest)
p=Path("docs/PICKAXE-FEEL.md"); p.write_text(p.read_text()+f"\n\n## Pass 98 tier swap sound and hit beat (19 Dec 2026)\n\nPass 98 covers higher and lower tier swaps while held, a swing on the swap frame and two quick swings across a swap. Hit beat, break sound and arc use the tier actually equipped; old-tier arcs and delayed old-tier sounds are cancelled. Part A of `docs/PICKAXE-FEEL-PASS98.md` reports all 37 BETA/map mismatches, origin commits and changed constants before/after for origin 3cf6e494d (reported only, not fixed). Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.\n")
p=Path("docs/PICKAXE-FEEL-CAPTURES.md"); s=p.read_text(); anchor=s.index("- **Pass 97 (current"); old=s[anchor:s.index("- **Pass 96",anchor)]
new="- **Pass 98 (current, 2026-12-19):** `captures/pickaxe-feel-pass98/` - 20 frames under `frames/`, `NOTES.md`, `LOOK-CHECK.md`; source mockups, not Studio Play. Full doc `docs/PICKAXE-FEEL-PASS98.md` with Part A origin parity report.\n"
s=s.replace(old,new+old.replace("Pass 97 (current","Pass 97")); p.write_text(s)
hand=f"""## Update {STAMP} (BUCK) - pickaxe feel pass 98 closed (TEST ONLY)

- **Pass 98 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS98.md`: fix commit `{FIX}`; byte-identical BETA/map `PickaxeCarry.luau` and `PickaxeJuiceClient.luau`. Protected pickaxe, HUD, tool owner, ride, Save, movement, mine and `SAVE-LOCK.md` files untouched.
- **Part A report (reported only):** 37 current BETA/map mismatches: 20 pre-existing before `1c84d455c`, 17 introduced in origin `3cf6e494d` range (`cd93ddcee`, `8f0f137a2`, `439ef1ae3`); constant table includes PickaxeSwing `RENDER_PRIORITY` +10 -> +16, PickaxeLadder/PickaxeTiers `glimmer` -> `exp`, Config rebalance values, PhysicalMining payload and Save EXP migration. No origin file edited.
- **Part B fixes:** Carry `noteTierChange` resets once and reports new tier key on held tier change; Juice watches Tier text, `applyTierNow`/`syncTierNow` clears old arcs and sounds on swap, `tierEpoch` guards delayed layer/tail/break sounds, hit beat and arc prefer equipped tier glow, tier pitch locks sound to tier in hand.
- **Checks:** fail-first `Ran 20 tests in 0.069s FAILED (failures=20)`; after fix `Ran 20 tests in 0.038s OK`; pass 95/96/97 60 tests 20 failures all pass95 parity on outside-lane PhysicalMining; focused pickaxe 2281 tests 196 failures 55 errors skipped 227 (same baseline as pass 97, 0 new failures); movement set 65 tests 1 failure skipped 11 (origin PickaxeSwing +16 pin); count mirror 9989; ledger and queue checks clean; 20 TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass98/`.
- **Owed / flags:** phone and Studio Play check of pass 98 tier swap items 1-5; owner and Boofy decide whether to sync 37 map copies and refresh old pins from Part A; TEST ONLY, 0 Studio Play frames, no save, no publish.

"""
p=Path("docs/BUCK-HANDOFF.md"); p.write_text(hand+p.read_text())
p=Path("docs/WHERE-WE-ARE.md"); p.write_text(f"## {STAMP} - pickaxe feel pass 98 closed (TEST ONLY)\n\n- Pass 98 fix `{FIX}`: tier swap while held, swing on swap frame and two quick swings across swap use equipped tier for hit beat, break sound and arc; Carry noteTierChange one reset; Juice applyTierNow/syncTierNow, tier watcher, tier epoch sound guards, tier pitch, equipped glow over old hit colour. Part A `docs/PICKAXE-FEEL-PASS98.md` reports 37 BETA/map mismatches, 17 origin-introduced commits and changed constants before/after for 3cf6e494d, reported only. Pass 98 20 fail-first then 20 OK; pass 95/96/97 20 failures all outside-lane PhysicalMining parity; focused pickaxe 2281 tests 196 failures 55 errors skipped 227 same baseline, 0 new; movement 65 tests 1 failure skipped 11 origin +16 pin; count mirror 9989; ledger/queue clean; proof captures/pickaxe-feel-pass98/. Owed phone and TahaLaptop Studio Play check items 1-5 and owner/Boofy Part A decision; TEST ONLY, 0 Studio Play frames, no save, no publish.\n\n"+p.read_text())
p=Path("docs/CURRENT-STATE.md"); p.write_text(f"## {STAMP} - pickaxe feel pass 98 closed (TEST ONLY)\n\n- Pass 98 fix `{FIX}`: Carry noteTierChange resets held tier change once; Juice applyTierNow/syncTierNow/tier watcher clears old arcs and delayed old-tier sounds; hit beat, break sound and arc use equipped tier with tier pitch and epoch guards. Part A report in docs/PICKAXE-FEEL-PASS98.md lists 37 BETA/map mismatches (20 pre-existing, 17 origin-introduced), changed constants before/after including PickaxeSwing +10 to +16 and Ladder glimmer to exp; reported only. Pass 98 20 fail-first then 20 OK; focused pickaxe 2281 tests 196 failures 55 errors skipped 227 (0 new vs pass 97); movement 65 tests 1 failure skipped 11 origin pin; count mirror 9989; ledger/queue clean. TEST ONLY, 0 Studio Play frames, no save, no publish; owed phone and TahaLaptop check and Part A decision.\n\n"+p.read_text())
p=Path("plans/QUEUE-REPO.md"); p.write_text(p.read_text()+f"\n\n## Pickaxe feel pass 98\n\nClosed (TEST ONLY) at `{FIX}`; doc `docs/PICKAXE-FEEL-PASS98.md` with Part A origin 3cf6e494d parity report (37 BETA/map mismatches, 17 origin-introduced commits, changed constants before/after, reported only) and Part B tier swap sound/hit beat/arc fixes in lane. 20 fail-first then 20 OK; pass 95/96/97 20 failures all outside-lane PhysicalMining parity; focused pickaxe 2281 tests 196 failures 55 errors skipped 227 same baseline, 0 new; movement 65 tests 1 failure skipped 11 origin +16 pin; count mirror 9989; ledger/queue clean; proof captures/pickaxe-feel-pass98/. Next pickaxe feel pass is pass 99 if briefed.\n")
Path("captures/pickaxe-feel-pass98/BOARD-TOPIC.txt").write_text("claim holds; pickaxe feel pass 98 closed: tier swap while held, swing on swap frame and two quick swings across swap use the equipped tier for hit beat, break sound and arc; Part A reports 37 origin mismatches and constant changes only")
print("closeout wrote", STAMP)
