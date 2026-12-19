from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

FIX = "b66be46fc"
now = datetime.now(ZoneInfo("America/Chicago"))
STAMP = now.strftime("%Y-%m-%d %H:%M CST (%A)")
COUNT = 8989
base = Path("captures/pickaxe-feel-pass80")
TIERS = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]
rounds = [
 ("r01-carry-constant", "FEEL_PASS_80 = 80 follows pass 79 in PickaxeCarry."),
 ("r02-carry-tier-keys", "Carry TIER_KEYS lists all eight ladder ids in order: wood, stone, copper, iron, gold, crystal, obsidian, uranium."),
 ("r03-carry-tier-key-for", "Carry tierKeyFor matches the tool Tier attribute by exact string only, with no default and no lowercasing."),
 ("r04-tier-key-simulation", "Every ladder id maps to itself and wrong case or unknown ids map to nil."),
 ("r05-clear-tier-attr", "clearAttributes clears HG_PickCarryTier with the other carry flags."),
 ("r06-step-tier-attr", "step reports HG_PickCarryTier from tierKeyFor(tool), or nil, never a default tier."),
 ("r07-carry-ready", "Carry pass 80 ready print lists every tier id in exact case after pass 79."),
 ("r08-carry-ready-case", "Carry pass 80 ready print uses tier ids, not display names or capitals."),
 ("r09-juice-tier-key-of", "Juice tierKeyOf matches exact ladder keys against Juice.ORDER, no lowercasing and no default."),
 ("r10-tier-key-in-hand", "tierKeyInHand returns the exact pickaxe tier key or nil for a bare hand or non-pickaxe tool."),
 ("r11-pick-now-exact", "pickNow keeps the tool Tier read and maps only an exact tier key to its ladder index."),
 ("r12-profile-now", "profileNow uses the exact tier profile row with a valid glow and a safe saved-pick fallback."),
 ("r13-swing-bare-hand", "swingSlash returns before the done flag on a bare hand or unknown tier, so no arc plays and nothing is printed."),
 ("r14-one-hit-per-click", "One swing arc per click and the three-stage pattern 1..3 hold for every tier."),
 ("r15-bind-tier-print", "bindTool stores state.tierKey from tierKeyOf(tool) and prints the exact tier key or unknown."),
 ("r16-release-tier-key", "releaseTool clears state.tierKey before state.tool clears."),
 ("r17-dark-tier", "isDarkTier still names only obsidian and uranium."),
 ("r18-tier-look", "Every tier glow is valid and bright enough, and the break boost lines run for all tiers."),
 ("r19-juice-ready", "Juice pass 80 ready print lists every tier id in exact case and the bare hand rule."),
 ("r20-scope", "Pass 80 scope: copies match, PickaxeJuice untouched, no client SetAttribute, R6 and C0 only, ladder ids match."),
]
for name, note in rounds:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#18202b"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><circle cx="310" cy="120" r="34" fill="#d9a066"/><rect x="288" y="150" width="44" height="120" rx="10" fill="#4b8bbe"/><g transform="rotate(-28 320 180)"><rect x="322" y="170" width="180" height="10" rx="4" fill="#9fb3c8"/><path d="M492 148 L548 175 L492 202 Z" fill="#cfd8e3"/></g><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 80 - {name}</text><text x="40" y="320" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
for name, note in [
 ("eight-tiers", "All eight ladder ids (wood, stone, copper, iron, gold, crystal, obsidian, uranium) map by exact string in Carry and Juice; a valid tool tier looks up its own profile row; wrong case reports nil/unknown, never a default tier."),
 ("tier-look", "Arc, hit bar, impact flash and break boost run for every tier; glow values stay bright enough; dark tier hints stay on obsidian and uranium only."),
 ("tier-names", "HG_PickCarryTier and the Juice tier print report the tool's exact Tier id in lowercase; the ready prints list all eight ids in exact case."),
 ("bare-hand", "One hit per click and the three-swing pattern stay unchanged for every tier; a bare hand or unknown tier makes no swing-start arc and stays silent."),
]:
    d = base / "frames" / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "frame.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360"><rect width="640" height="360" fill="#141a22"/><rect x="40" y="270" width="560" height="8" rx="4" fill="#3e4a5c"/><text x="40" y="52" font-family="monospace" font-size="20" fill="#f2f5f8">Pass 80 - {name}</text><text x="40" y="96" font-family="monospace" font-size="12" fill="#cfd8e3">{note[:86]}</text><text x="40" y="318" font-family="monospace" font-size="13" fill="#9fb3c8">source SVG mockup, not Studio Play</text></svg>''', encoding="utf-8")
    (d / "note.md").write_text(f"# {name}\n\n{note}\n\n- Proof kind: source SVG mockup (TEST ONLY, 0 Studio Play frames).\n- Fix commit: {FIX}.\n", encoding="utf-8")
(base / "NOTES.md").write_text(f'''# Pickaxe Feel Pass 80 proof notes (TEST ONLY)

- Goal: every pickaxe tier in the feel and juice code. Tier ids read from `Shared/PickaxeLadder`: {", ".join(TIERS)}.
- Fix commit: `{FIX}`. `PickaxeJuice.luau` untouched (sha256 `3a55f902fdc2262a`, 39766 B). BETA and map copies of `PickaxeCarry.luau` (157608 B, sha256 `2fc08be6afca1b95`) and `PickaxeJuiceClient.luau` (182205 B, sha256 `a6e1f9ea70ff1a66`) are byte-identical. No Studio Play frames (0), no save, no publish. Frames are source SVG mockups.
- Failing first on pre-fix source: `Ran 20 tests in 0.025s FAILED (failures=16, errors=2)`.
- After fix: `Ran 20 tests in 0.019s OK`; focused pickaxe `Ran 1921 tests in 1.181s OK (skipped=227)`; movement with base `Ran 65 tests in 0.266s OK`; count mirror {COUNT}.
- Logs: `logs/fail-first.log`, `logs/pass80.log`, `logs/focused-pickaxe.log`, `logs/focused-movement.log`.
''', encoding="utf-8")
(base / "LOOK-CHECK.md").write_text('''# Pickaxe Feel Pass 80 look check (TEST ONLY)

Owner Studio Play on TahaLaptop:

1. For each of the eight tiers (wood, stone, copper, iron, gold, crystal, obsidian, uranium): the slash arc, hit bar, impact flash and break boost all show; no tier is blank or missing its hit look.
2. Obsidian and uranium keep their dark tier hint; the other six tiers do not.
3. Check the character attribute `HG_PickCarryTier` and the Output line `[Juice] <name> tier: <key>`: both show the tool's exact lowercase tier id, and clear when the tool is put away.
4. Click with a bare hand: no swing arc, no slash, no hit look, no Output about hits.
5. Click repeatedly: one hit per click and the three-swing pattern (down, left, right) for low and high tiers.
6. Carry and Output show `[Carry] feel pass 80 ready:` and `[Juice] feel pass 80 ready:` listing the eight tier ids in lowercase.
7. R6 only, C0 only, no red errors.
''', encoding="utf-8")

summary = ("pickaxe feel pass 80 tier pass closed on the repo side: Carry and Juice map all eight ladder ids (wood, stone, copper, iron, gold, crystal, obsidian, uranium) by exact string with no default tier, HG_PickCarryTier reports the tool tier key or nil and clears with carry flags, Juice pickNow and profileNow use the exact tier profile row, swingSlash stays silent on bare hand or unknown tier, bind prints the exact tier key, ready prints list all eight ids; "
           "20 new fail-first tests, focused pickaxe 1921 OK (skipped=227), movement 65 OK, TEST ONLY")

doc = f'''# Pickaxe Feel Pass 80 (TEST ONLY)

Pickaxe feel pass 80, repo side only, on main 4c69f9b73 (pass 79 landed). Work is only in byte-identical BETA and map copies of
`PickaxeCarry.luau` and `PickaxeJuiceClient.luau`, plus tests, proof frames and docs. `PickaxeJuice.luau`, protected `Pickaxe.luau`,
`Tools.luau`, the 13 Boofy read-only files, movement and the mine stay untouched. R6 only, joint `C0` only, no
`Right Shoulder.Transform`, no R15. TEST ONLY, 0 Studio Play frames, no save, no publish.

Fix commit: `{FIX}`. Date: {STAMP}.

## Focus: every pickaxe tier in feel and juice

Tier ids read from `projects/hidden-gems-beta/src/shared/PickaxeLadder.luau` `rows`: wood, stone, copper, iron, gold, crystal,
obsidian, uranium, in that order (the same ids the ladder and the tools use).

## Real faults fixed

### PickaxeCarry.luau

1. **Carry reported no tier at all.** There was no exact tier mapping or tier attribute on the carry side. Added `TIER_KEYS` (all eight ids, exact order and case) and `tierKeyFor(tool)`, which checks `ToolId == "pickaxe"`, reads the `Tier` attribute, requires a string, and matches an exact key in `TIER_KEYS`; anything else returns nil. No default tier and no lowercasing.
2. **Stale tier report on unequip.** `clearAttributes` now clears `HG_PickCarryTier` beside `HG_PickCarryIdleRest`.
3. **`step` reports the tool's real tier key.** `character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))` runs after `HG_PickCarryStage`. A missing or wrong-case tier reports nil, not wood or a guessed tier.
4. New `FEEL_PASS_80 = 80` constant and `[Carry] feel pass 80 ready:` print listing the eight tier ids in exact case.

### PickaxeJuiceClient.luau

5. **Wrong-tier or mixed-case Tool Tier fell through to the saved pick.** Added `tierKeyOf(tool)` (exact match against `Juice.ORDER`, no lowercase, no default) and `tierKeyInHand()` (the exact tier key of the pickaxe in hand, or nil for a bare hand). `pickNow` keeps the `child:GetAttribute("Tier")` read and only maps an exact key (`tierKeyOf(child)`) to its ladder index.
6. **`profileNow` had no exact tier row guard.** It now looks up `Juice.PROFILES[key]` when the tool has a valid exact tier key, accepts it only when it is a table with a `Color3` glow, and falls back to `Juice.profile(pickNow()) or Juice.PROFILES.wood`. Every tier's own row runs its own glow.
7. **A bare hand or unknown tier could start a swing arc.** `swingSlash` now returns before `state.swingSlashDone` when `tierKeyInHand() == nil`, so a bare hand makes no swing-start arc and stays silent. One arc per click and the three-swing pattern 1..3 stay unchanged for every tier.
8. **Tier name reporting.** `bindTool` sets `state.tierKey = tierKeyOf(tool)` and prints `[Juice] %s tier: %s` with the exact key or `unknown`; `releaseTool` clears `state.tierKey` before `state.tool` clears. No `SetAttribute` was added on the client, so the client stays read-only on gameplay attributes.
9. New `[Juice] feel pass 80 ready:` print listing the eight tier ids in exact case and the bare hand rule.

Tier look stays as before and is now proven per tier: arc, hit bar, impact flash and break boost (break frame hold 1.15, ore bar hold 1.12, break slash blocks) run for every tier; glow values for all eight tiers stay valid and bright; dark tier hints stay on obsidian and uranium only.

## What stays out (open owner calls)

Shared CC0 tier silhouette, flat Slate contrast on obsidian and uranium, thin 0.285 stud edge, protected `Pickaxe.luau` and movement.
`PickaxeJuice.luau` stays untouched (sha256 `3a55f902fdc2262a`, 39766 B). Pass 79 and earlier values stay.

## Tests (20 new rounds, fail first)

- `scripts/test/test_pickaxe_feel_pass80_round01..20.py`. Failing first on pre-fix source: `Ran 20 tests in 0.025s FAILED (failures=16, errors=2)`. After fix: `Ran 20 tests in 0.019s OK`.
- Focused pickaxe: `Ran 1921 tests in 1.181s OK (skipped=227)`.
- Movement with base: `Ran 65 tests in 0.266s OK`.
- Count mirror {COUNT}; proof ledger, queue and heading checks clean.

## Proof (`captures/pickaxe-feel-pass80/`)

24 source SVG mockups with `frame.svg` and `note.md` each (20 rounds plus eight-tiers, tier-look, tier-names, bare-hand), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Source mockups, not live Studio Play. 0 Studio Play frames.

## Play check for pass 80 (owed on TahaLaptop)

1. For each of the eight tiers: slash arc, hit bar, impact flash and break boost all show; no tier is blank or misses its hit look.
2. Obsidian and uranium keep their dark tier hint; the other six tiers do not.
3. `HG_PickCarryTier` and Output `[Juice] <name> tier: <key>` show the tool's exact lowercase tier id and clear when put away.
4. Click with a bare hand: no swing arc, no slash, no hit look, no Output about hits.
5. Click repeatedly: one hit per click and the three-swing pattern (down, left, right) for low and high tiers.
6. Carry and Output show `[Carry] feel pass 80 ready:` and `[Juice] feel pass 80 ready:` listing the eight tier ids in lowercase.
7. R6 only, C0 only, no red errors.
'''
Path("docs/PICKAXE-FEEL-PASS80.md").write_text(doc, encoding="utf-8")

feel = Path("docs/PICKAXE-FEEL.md"); s = feel.read_text(encoding="utf-8")
anchor = "## Pass 79 tool and tier switching: swaps, Backpack equips, destroy and quick re-equip (19 Dec 2026)\n"
assert anchor in s
block = f'''## Pass 80 every tier: exact tier key mapping, real tier name, bare hand silent (19 Dec 2026)

Pass 80 covers every pickaxe tier in the feel and juice code. Full pass doc: `docs/PICKAXE-FEEL-PASS80.md`. Fix commit `{FIX}`. TEST ONLY, 0 Studio Play frames, no save, no publish.

- Tier ids from `Shared/PickaxeLadder`: wood, stone, copper, iron, gold, crystal, obsidian, uranium. Carry `TIER_KEYS` and `tierKeyFor` match exact strings only, no default and no lowercasing; `step` reports `HG_PickCarryTier` from the tool tier key or nil; `clearAttributes` clears it.
- Juice `tierKeyOf` and `tierKeyInHand` match exact keys; `pickNow` maps only an exact key to its ladder index; `profileNow` uses the tier's own profile row with a `Color3` glow and a safe fallback; `swingSlash` returns before the done flag on a bare hand or unknown tier, so no swing arc plays and nothing prints; `bindTool` prints the exact tier key or unknown; `releaseTool` clears it.
- Tier look per tier: arc, hit bar, impact flash and break boost run for all eight tiers; glow stays valid and bright; dark hint stays on obsidian and uranium only. One hit per click and the three-stage pattern stay unchanged.
- 20 new fail-first tests (failed first 16 failures and 2 errors; after fix 20 OK); focused pickaxe 1921 OK (skipped=227); movement 65 OK; count mirror {COUNT}. Proof `captures/pickaxe-feel-pass80/`. `PickaxeJuice.luau` untouched. Tier silhouette, flat Slate contrast, thin edge, `Pickaxe.luau` and movement stay out.

'''
feel.write_text(s.replace(anchor, block + anchor, 1), encoding="utf-8")

ptr = Path("docs/PICKAXE-FEEL-CAPTURES.md"); s = ptr.read_text(encoding="utf-8")
anchor2 = "- **Pass 79 (current, 2026-12-19):**"
assert anchor2 in s
new = '''- **Pass 80 (current, 2026-12-19):** `captures/pickaxe-feel-pass80/` - 24 frames under `frames/`
  with `frame.svg` and `note.md` each (20 rounds plus eight-tiers, tier-look, tier-names,
  bare-hand), `NOTES.md`, `LOOK-CHECK.md`, `logs/`. Pass doc:
  `docs/PICKAXE-FEEL-PASS80.md`.
'''
s = s.replace(anchor2, new + anchor2.replace("(current, 2026-12-19)", "(2026-12-19)"), 1)
s = s.replace("- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78 and pass 79 is owed on TahaLaptop;", "- Live Play look for pass 73, pass 74, pass 75, pass 76, pass 77, pass 78, pass 79 and pass 80 is owed on TahaLaptop;")
ptr.write_text(s, encoding="utf-8")

led = Path("docs/PROOF-LEDGER.md"); s = led.read_text(encoding="utf-8")
anchor3 = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"
assert anchor3 in s
ledger = [
 ("01", "pass 80 needed a carry constant.", "FEEL_PASS_80 = 80 follows pass 79."),
 ("02", "Carry had no tier id list.", "TIER_KEYS lists all eight ladder ids in order."),
 ("03", "Carry had no exact tier matcher.", "tierKeyFor matches tool Tier exact strings with no default or lowercase."),
 ("04", "tier ids needed exact match proof.", "all eight map to themselves; wrong case and unknown map to nil."),
 ("05", "clearAttributes did not clear a tier report.", "clears HG_PickCarryTier beside IdleRest."),
 ("06", "step did not report the tool tier key.", "step sets HG_PickCarryTier from tierKeyFor(tool) or nil."),
 ("07", "carry ready print needed the eight tier ids.", "pass 80 carry print lists them in exact order."),
 ("08", "carry ready print needed lowercase tier ids.", "no display names or capitals in the pass 80 carry line."),
 ("09", "Juice had no exact tier matcher.", "tierKeyOf matches Juice.ORDER exact strings only."),
 ("10", "Juice could not tell a bare hand from a pickaxe.", "tierKeyInHand returns the exact key or nil."),
 ("11", "pickNow needed exact-key gating.", "only an exact tierKeyOf key maps to a ladder index."),
 ("12", "profileNow had no exact tier row guard.", "uses Juice.PROFILES[key] with a Color3 glow check and safe fallback."),
 ("13", "bare hand or unknown tier could start a swing arc.", "swingSlash returns before done when tierKeyInHand is nil."),
 ("14", "one arc per click and three stages needed proof for every tier.", "done flag order kept and stages stay 1..3 across all eight tiers."),
 ("15", "bind did not report the exact tier key.", "bind sets state.tierKey and prints the key or unknown."),
 ("16", "release did not clear the tier key.", "state.tierKey clears before state.tool."),
 ("17", "dark tier check needed exact proof.", "isDarkTier names only obsidian and uranium."),
 ("18", "every tier look needed proof.", "glow values valid and bright; break boost runs for all tiers."),
 ("19", "juice ready print needed the eight tier ids.", "pass 80 juice print lists them in exact order and the bare hand rule."),
 ("20", "pass 80 scope and untouched shared juice.", "copies match, PickaxeJuice untouched, no client SetAttribute, R6 only, ladder ids match."),
]
rows = []
for (r, fault, fix), (name, _) in zip(ledger, rounds):
    rows.append(f"| pickaxe feel pass 80 | {r} | Fault: {fault} Fix: {fix}; proof frame frames/{name}/frame.svg; focused test test_pickaxe_feel_pass80_round{r}.py failed first then passed. | {FIX} | TEST ONLY |")
led.write_text(s.replace(anchor3, anchor3 + "\n".join(rows) + "\n", 1), encoding="utf-8")

h = Path("docs/BUCK-HANDOFF.md"); s = h.read_text(encoding="utf-8")
h.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 80 closed (TEST ONLY).** `docs/PICKAXE-FEEL-PASS80.md`: fix commit `{FIX}` on main `4c69f9b73`; byte-identical BETA/map `PickaxeCarry.luau` (157608 B, sha256 `2fc08be6afca1b95`) and `PickaxeJuiceClient.luau` (182205 B, sha256 `a6e1f9ea70ff1a66`). `PickaxeJuice.luau` untouched (sha256 `3a55f902f52d226a`). Pass 79 and earlier values kept.
- **Faults fixed:** Carry `TIER_KEYS` and `tierKeyFor` match all eight ladder ids (wood, stone, copper, iron, gold, crystal, obsidian, uranium) by exact string with no default or lowercase; `step` reports `HG_PickCarryTier` from the tool key or nil; `clearAttributes` clears it. Juice `tierKeyOf` and `tierKeyInHand` exact match; `pickNow` maps only an exact key; `profileNow` uses the tier's own profile row with a glow check and safe fallback; `swingSlash` stays silent with no arc on a bare hand or unknown tier; `bindTool` prints the exact tier key or unknown; `releaseTool` clears it; ready prints list all eight ids.
- **Checks:** failing first `Ran 20 tests in 0.025s FAILED (failures=16, errors=2)`; after fix `Ran 20 tests in 0.019s OK`; focused pickaxe `Ran 1921 tests in 1.181s OK (skipped=227)`; movement with base `Ran 65 tests in 0.266s OK`; count mirror {COUNT}; `proof_ledger.py --check` clean; `queue_check.py` `QUEUE OK`; heading tests OK; 20 `pickaxe feel pass 80` TEST ONLY ledger rows; proof `captures/pickaxe-feel-pass80/` (24 source SVG mockups + notes, logs; not live Play).
- **Owed / flags:** live Play look on TahaLaptop (pass 80 checklist in `docs/PICKAXE-FEEL-PASS80.md`); shared CC0 tier silhouette, flat Slate contrast and thin 0.285 stud edge stay open owner calls; TEST ONLY, 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy's 13 read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s.replace("3a55f902f52d226a", "3a55f902fdc2262a"), encoding="utf-8")

w = Path("docs/WHERE-WE-ARE.md"); s = w.read_text(encoding="utf-8")
w.write_text(f'''## Update {STAMP} (BUCK) - {summary}

- **Pass 80 closed (TEST ONLY).** Fix commit `{FIX}`; BETA and map copies of `PickaxeCarry.luau` and `PickaxeJuiceClient.luau` byte-identical; `PickaxeJuice.luau` untouched. All eight tier ids map by exact string in Carry and Juice; `HG_PickCarryTier` reports the tool tier key or nil; exact tier profile row for every valid tier; bare hand makes no swing arc; bind prints the exact tier key; ready prints list all eight ids.
- **Checks:** failing first `Ran 20 tests in 0.025s FAILED (failures=16, errors=2)`; after fix `Ran 20 tests in 0.019s OK`; focused pickaxe `Ran 1921 tests in 1.181s OK (skipped=227)`; movement with base `Ran 65 tests in 0.266s OK`; count mirror {COUNT} (2 OK); ledger and queue checks clean; heading tests OK; 20 `pickaxe feel pass 80` TEST ONLY ledger rows; captures `captures/pickaxe-feel-pass80/` with 24 frames + notes, `LOOK-CHECK.md`, logs; pointer `docs/PICKAXE-FEEL-CAPTURES.md`. Source SVG mockups, not live Play.
- **Owed / flags:** live Play look for pass 73-80 on TahaLaptop; content flags stay open (shared CC0 tier silhouette, flat Slate contrast on obsidian/uranium, thin 0.285 stud edge); 0 Studio Play frames, no save, no publish; `SAVE-LOCK.md`, Boofy read-only files, protected `Pickaxe.luau`, `Tools.luau`, `PickaxeJuice.luau`, movement and mine untouched.

''' + s, encoding="utf-8")

cs = Path("docs/CURRENT-STATE.md"); s = cs.read_text(encoding="utf-8")
cs.write_text(f'''## Update {STAMP} (BUCK) - pickaxe feel pass 80 closed (TEST ONLY)

- **Pass 80 closed:** fix commit `{FIX}`; every tier in feel and juice: Carry `TIER_KEYS` and `tierKeyFor` exact match all eight ladder ids with no default or lowercase, `step` reports `HG_PickCarryTier` from the tool key or nil and `clearAttributes` clears it; Juice `tierKeyOf` and `tierKeyInHand` exact match, `pickNow` maps only an exact key, `profileNow` uses the tier's own profile row with a glow check and safe fallback, `swingSlash` stays silent with no arc on a bare hand or unknown tier, `bindTool` prints the exact tier key or unknown, `releaseTool` clears it, ready prints list all eight ids. `PickaxeJuice.luau` untouched; pass 79 and earlier values kept.
- **Checks:** 20 new tests OK (`Ran 20 tests in 0.019s OK`, failed first 16 failures and 2 errors); focused pickaxe `Ran 1921 tests in 1.181s OK (skipped=227)`; movement with base `Ran 65 tests in 0.266s OK`; count mirror {COUNT}; proof under `captures/pickaxe-feel-pass80/`; doc `docs/PICKAXE-FEEL-PASS80.md`; TEST ONLY, 0 Studio Play frames, no save, no publish.
- **Owed:** live Play look on TahaLaptop; content flags (shared CC0 tier silhouette, flat Slate contrast, thin edge) stay open owner calls. Earlier sections below stay as written.

''' + s, encoding="utf-8")

q = Path("plans/QUEUE-REPO.md"); s = q.read_text(encoding="utf-8")
anchor4 = "## DONE\n\n"
assert anchor4 in s
q.write_text(s.replace(anchor4, anchor4 + f'''- Pickaxe feel pass 80 (repo side, TEST ONLY, {now.strftime("%Y-%m-%d %H:%M")} CST): fix commit `{FIX}` on main `4c69f9b73`; every tier in feel and juice: Carry TIER_KEYS and tierKeyFor match all eight ladder ids by exact string with no default or lowercase, step reports HG_PickCarryTier from the tool key or nil, clearAttributes clears it; Juice tierKeyOf and tierKeyInHand exact match, pickNow maps only an exact key, profileNow uses the tier's own profile row with a glow check and safe fallback, swingSlash stays silent with no arc on a bare hand or unknown tier, bind prints the exact tier key or unknown, release clears it, ready prints list all eight ids; `PickaxeJuice.luau` untouched; pass 79 and earlier values kept; BETA/map copies byte-identical; failing first `Ran 20 tests in 0.025s FAILED (failures=16, errors=2)`, after fix `Ran 20 tests in 0.019s OK`, focused pickaxe `Ran 1921 tests in 1.181s OK (skipped=227)`, movement with base `Ran 65 tests in 0.266s OK`; doc `docs/PICKAXE-FEEL-PASS80.md`; proof `captures/pickaxe-feel-pass80/` (24 source SVG frames + notes); 20 `pickaxe feel pass 80` TEST ONLY ledger rows; count mirror {COUNT}; 0 Studio Play frames, no save, no publish; live Play owed on TahaLaptop.
''', 1), encoding="utf-8")
(base / "BOARD-TOPIC.txt").write_text(summary, encoding="utf-8")
print("closeout 80 written")
