from __future__ import annotations
import pathlib, re
from datetime import datetime
from zoneinfo import ZoneInfo

NOW = datetime.now(ZoneInfo('America/Chicago')).strftime('%Y-%m-%d %H:%M %Z')
ROUNDS = [
 ("DeepWell.keyOf reads UserId on a non-Instance player, so a bad player errors the profile key.", "`DeepWell.keyOf` now returns `dw_0` unless player is an Instance before reading `player.UserId`."),
 ("DeepWell.saveProfile looks up and saves a profile for a bad player, so a non-Instance key can reach the store path.", "`DeepWell.saveProfile` now returns unless player is an Instance before reading `profiles[player]`."),
 ("DeepWell.push writes DW_ attributes on a non-Instance player, so a bad player errors the Deep Well refresh.", "`DeepWell.push` now returns unless player is an Instance before reading `profiles[player]` and setting attributes."),
 ("DeepWell.state returns state for a bad player and can call walletShards on it, so a non-Instance reaches the wallet path.", "`DeepWell.state` now returns the zero state unless player is an Instance before reading `profiles[player]`."),
 ("DeepWell.addDust accepts a bad player and reaches the wallet add path, so a non-Instance errors a Dust payout.", "`DeepWell.addDust` now returns 0 unless player is an Instance before reading the amount."),
 ("DeepWell.pull accepts a bad player and passes it into paidPull, so a non-Instance errors the paid pull.", "`DeepWell.pull` now returns `{ ok = false, reason = \"bad player\" }` unless player is an Instance before reading `profiles[player]`."),
 ("DeepWell.rollRank calls rng:NextNumber on a bad RNG, so a non-Random value errors a roll.", "`DeepWell.rollRank` now returns `C` unless rng is a Random before calling `NextNumber`."),
 ("DeepWell.beginPaidPull accepts a bad player and reads busy/cooldown tables with any key, so bad input enters the paid pull gate.", "`DeepWell.beginPaidPull` now returns `false, \"bad player\", 0` unless player is an Instance before the busy check."),
 ("DeepWell.part creates a Part and writes properties from bad input, so a bad parent or part field errors the portal build.", "`DeepWell.part` now returns nil unless parent is an Instance, name is a string, size is Vector3, cf is CFrame, color is Color3, material is an EnumItem and extra is nil or a table."),
 ("DeepWell.buildGirl reads id on a bad girl table, so a bad entry errors the Deep Well girl build.", "`DeepWell.buildGirl` now returns nil unless girl is a table with a string id before reading `GIRL_LOOK[girl.id]`."),
 ("TravelDoors._corral creates a Part and writes properties from bad input, so a bad parent or field errors the door build.", "`TravelDoors._corral` now returns nil unless parent is an Instance, name is a string, size and at are Vector3, colour is Color3 and material is an EnumItem."),
 ("TravelDoors.piece calls FindFirstChild with a bad model or name, so bad input errors the door part step.", "`TravelDoors.piece` now returns nil unless model is an Instance, name is a string, size is Vector3, at is CFrame, colour is Color3 and material is an EnumItem."),
 ("TravelDoors.buildDoor calls FindFirstChild with a bad holder or door, so bad input errors the door build.", "`TravelDoors.buildDoor` now returns nil unless holder is an Instance, door is a table with a string key, and index and yaw are finite numbers."),
 ("TravelDoors.joinSource calls GetJoinData on a non-Instance player, so bad input errors the arrival source read.", "`TravelDoors.joinSource` now returns `0, \"\"` unless player is an Instance before reading join data."),
 ("TravelDoors.placeOnArrival reads player.Name and player attributes without a player check, so a non-Instance player errors the arrival.", "`TravelDoors.placeOnArrival` now returns false unless player is an Instance; the existing char and layout guards stay before `char:FindFirstChild`."),
 ("TravelDoors.finish writes attributes and reads Name on a bad player or door, so bad input errors the refusal path.", "`TravelDoors.finish` now returns unless player is an Instance, door is a table and reason is a string before the token check."),
 ("TravelDoors.succeed reads tokens and writes attributes for a bad player or door, so bad input errors the success path.", "`TravelDoors.succeed` now returns unless player is an Instance and door is a table before reading the token."),
 ("TravelDoors.nextToken indexes tokens with a bad player and returns a count, so bad input enters the token table.", "`TravelDoors.nextToken` now returns 0 unless player is an Instance before writing `tokens[player]`."),
 ("TravelDoors.startPortalLoop writes attributes on a non-Instance holder, so bad input errors the portal loop start.", "`TravelDoors.startPortalLoop` now returns unless holder is an Instance before reading `HG_PortalLoop`."),
 ("TravelDoors.travel accepts a bad player or door and reaches the save and attempt path, so bad input errors a travel start.", "`TravelDoors.travel` now returns unless player is an Instance and door is a table before reading the cooldown."),
]
assert len(ROUNDS) == 20
WORLD_MAP = {i: i + 1 for i in range(1, 20)}

base = pathlib.Path('captures/map-audit-pass35')
base.mkdir(parents=True, exist_ok=True)
(base / 'README.md').write_text(
"""# Map audit pass 35 proofs (combined map + world pass 16, TEST ONLY)

Pass 35 is 20 fresh map/world rounds on current main after pass 34, merged with the world walk-around lane. World pass 16 was open with only round 1 landed (`03fc3de8a`/`1c968e68f`, `WalletLogic.balance`); its remaining rounds 2-20 are folded into pass 35 rounds 1-19, and pass 35 round 20 is the extra combined map/world round. World pass 16 is closed on the repo side in `docs/WORLD-AUDIT-PASS16.md`.

All 20 rounds are source and focused-test proof only. No Studio Play bridge or PC is reachable from this cloud chat, so no real Studio Play frames were taken; **0 Studio Play frames** exist in this pass. Real Studio Play walk-around proof on TahaLaptop is still owed. Lighting stays dim and hazy; no lighting pass was run. HUD, lighting, movement, pickaxe, card, NPC and Boofy read-only files were not touched. The count mirror was left to the board lane.

The world files `DeepWell.luau` and `TravelDoors.luau` stay byte-identical between map and BETA. The two open world stale pins are fixed in their tests without weakening: `test_world_pass7_round12` and `test_world_pass9_round16`. The failing-first log is `failing-first.log`.
""", encoding='utf-8')
for i, (fault, fix) in enumerate(ROUNDS, 1):
    d = base / ('round-%02d' % i)
    d.mkdir(exist_ok=True)
    world_note = (f"World pass 16 round {WORLD_MAP[i]} folded into this combined pass 35 round {i}." if i in WORLD_MAP else "Extra combined map/world round beyond the world pass 16 fold.")
    (d / 'proof.md').write_text(f"""# Map audit pass 35 round {i:02d} / world pass 16 folded (TEST ONLY)

- **Fault:** {fault}
- **Fix:** {fix}
- **Focused test:** `test_map_pass35_round{i}` failed first then 1 test OK; proof `captures/map-audit-pass35/round-{i:02d}/proof.md`.
- **World pass 16 fold:** {world_note}
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat; 0 Studio Play frames were taken, so this is TEST ONLY and real Studio Play proof on TahaLaptop stays owed.

Lighting stays dim and hazy: no lighting values or look pass were changed. Save, publish, `SAVE-LOCK.md`, Boofy's 13 read-only files, HUD, movement, pickaxe, card and NPC files were not touched. World map and BETA copies stay byte-identical.
""", encoding='utf-8')

table = "\n".join(f"| {i} | {f} | {x} | `test_map_pass35_round{i}` 1 test OK; proof `captures/map-audit-pass35/round-{i:02d}/proof.md`. Studio Play owed. |" for i, (f, x) in enumerate(ROUNDS, 1))
log = "\n".join(f"- **Round {i}:** {f} Fixed: {x} `test_map_pass35_round{i}` failed first then passed; Play owed." for i, (f, x) in enumerate(ROUNDS, 1))
doc = f"""# Map audit pass 35 (combined map + world pass 16, TEST ONLY)

Pass 35 is a full 20-round map/world walk-around cycle on current `main` after pass 34 (`aca44bfac`). Pass 35 was free on newest `main` at claim time and was claimed with a Central-time board heading (`932ef6bee`, 02:14 CST) before source edits. Master's call puts the map pass and the world walk-around pass in the same combined lane: world pass 16 was open with only round 1 landed, so its remaining rounds 2-20 are folded into this combined pass (rounds 1-19) and pass 35 round 20 is the extra combined map/world round. World pass 16 is closed on the repo side; see `docs/WORLD-AUDIT-PASS16.md`.

The rounds cover the shared world files `DeepWell.luau` (R1-R10) and `TravelDoors.luau` (R11-R20), each kept byte-identical between map and BETA. All rounds are TEST ONLY with **0 Studio Play frames**: no Studio Play bridge or PC is reachable from this cloud chat, so real Studio Play walk-around proof on TahaLaptop stays owed. Lighting stays dim and hazy; no lighting pass was run. Master dropped movement passes (closed through 48) and dropped the BETA v794 restore (stay on v828); no movement rounds were queued or run. The count mirror was left to the board lane.

## World pass 16 closure and stale pins

- **World pass 16 round 1 already on `main`:** `scripts/test/test_world_pass16_round01.py` (`WalletLogic.balance` clamps a negative stored balance to zero), landed at `03fc3de8a`/`1c968e68f`.
- **Remaining rounds folded:** world pass 16 rounds 2-20 map to pass 35 rounds 1-19; pass 35 round 20 is the extra combined round. World pass 16 is closed in `docs/WORLD-AUDIT-PASS16.md`.
- **Stale pin 1 fixed:** `scripts/test/test_world_pass7_round12.py::test_ground_ray_flags_present` now expects `safeFallback + 40` and the `safeFallback` guard on the BETA and map Server `TravelDoors` copies, while the map Top copy keeps its own older `fallback + 40` body. The ray flags and ordering checks stay.
- **Stale pin 2 fixed:** `scripts/test/test_world_pass9_round16.py::test_stop_walk_and_watch_save_fallback_18` now expects the pcall `return hum.WalkSpeed` and `savedWalk = speed` or fallback in both `stopWalk` and `watch`, on both `TalkBox` copies. The finite, positive and ordering checks stay.

## Round table

| Round | Fault | Fix | Check |
| --- | --- | --- | --- |
{table}

## Close-out

- All 20 focused pass 35 tests failed first (`Ran 20 tests in 0.004s`, `FAILED (failures=20)`) and passed after the fixes (`Ran 20 tests in 0.004s`, `OK`).
- The 2 fixed world stale pins pass (`Ran 2 tests OK`); 157 existing test files that mention `DeepWell` or `TravelDoors` pass (`Ran 383 tests in 0.102s`, `OK (skipped=190)`); old map-lane pins and pass 16/31/32/33/34 pin checks pass (`Ran 111 tests in 0.016s`, `OK (skipped=9)`).
- Files changed: `DeepWell.luau` (map and BETA copies byte-identical, R1-R10), `TravelDoors.luau` (map and BETA copies byte-identical, R11-R20), 20 new pass 35 tests, the 2 fixed world stale pins, proofs, ledger, board, queue, map doc and world pass 16 doc. No HUD, lighting, movement, pickaxe, card/NPC, Boofy read-only or protected `Pickaxe.luau` files were touched; `SAVE-LOCK.md` read only.
- **Real Studio Play:** no Studio Play bridge or PC is reachable from this cloud chat. No real Play frames were taken and 0 Studio Play frames exist in this pass; the pass stays TEST ONLY and real Studio Play proof on TahaLaptop is owed. One real proof is enough.
- Full suite result is noted below after the close tree is committed. The count mirror is left to the board lane and was not edited by pass 35.
- Proofs are under `captures/map-audit-pass35/README.md` and `round-01..20/proof.md`; 20 `map pass 35` TEST ONLY ledger rows sit before pass 34; five Central-time `FROM: BUCK` claim-holds headings are on `BOARD-BUFFY.md`.

## Open items

- Real Studio Play walk-around proof on TahaLaptop is still owed (0 Studio Play frames in this cloud chat): spawn and mine-mouth sign; quest board and quest notice; left tracker; HUD at 320 px (health, shards, tracker, buttons, notices, no overlap); Guidebook pages and buy; bag inventory and equip; wall wallet and shop Shards; great tree route climb and lookout; ring gate open and travel; doors, plaza rim and floor edges; Deep Well arrival light delay; Lost Meridian return walk; grade III seam mining; great tree climb. One real proof is enough.
- The count mirror stays with the board lane; pass 35 added 20 tests and did not edit `README.md` or `projects/hidden-gems/progress.json`.
- Lighting stays dim and hazy; do not resume lighting passes.
- Master calls recorded on origin: movement passes are dropped and BETA v794 restore is dropped (stay on v828); the other 4 Master decisions stay open (`SAVE-LOCK.md` PUBLISHED line, leftover temp workflows, `14fa9a75` edits to Boofy read-only files, protected `Pickaxe.luau`).

## Round log

{log}
"""
pathlib.Path('docs/MAP-AUDIT-PASS35.md').write_text(doc, encoding='utf-8')

world_rows = "\n".join(f"| {i} | {WORLD_MAP[i]} | {f} | {x} | `test_map_pass35_round{WORLD_MAP[i]}` 1 test OK; proof `captures/map-audit-pass35/round-{WORLD_MAP[i]:02d}/proof.md`. Studio Play owed. |" for i, (f, x) in enumerate(ROUNDS[:19], 2))
world_doc = f"""# World audit pass 16 (folded into combined map + world pass 35, TEST ONLY)

World pass 16 was open on current `main` with only round 1 landed. Master's call merges the map pass and the world walk-around pass into one combined lane, so world pass 16 is **CLOSED on the repo side** by folding its remaining rounds 2-20 into map audit pass 35 rounds 1-19. Pass 35 round 20 is the extra combined map/world round. The combined lane doc is `docs/MAP-AUDIT-PASS35.md`; proofs are under `captures/map-audit-pass35/`; ledger rows are `map pass 35` rows 1-20 in `docs/PROOF-LEDGER.md`.

## Round 1 (landed before this combined pass)

- **File / fault:** `WalletLogic.balance` returned a finite negative stored value raw, so a typed number reader handed a negative balance to the HUD and shop.
- **Fix / test:** `WalletLogic.balance` now returns 0 when `raw < 0`; `scripts/test/test_world_pass16_round01.py` passed. Map and BETA `WalletLogic.luau` copies are byte-identical.
- **Landing commits:** `03fc3de8a` / `1c968e68f`.
- **Proof level:** TEST ONLY; 0 Studio Play frames; real Studio Play walk-around proof on TahaLaptop stays owed.

## Remaining rounds 2-20 (folded into combined pass 35 rounds 1-19)

| World round | Pass 35 round | Fault | Fix | Check |
| --- | --- | --- | --- | --- |
{world_rows}

## Extra combined round (pass 35 round 20)

Pass 35 round 20 is the extra combined map/world guard in `TravelDoors.travel`: {ROUNDS[19][0]} Fixed: {ROUNDS[19][1]} `test_map_pass35_round20` 1 test OK.

## Close-out

- **World pass 16 closed on the repo side:** round 1 landed at `03fc3de8a`/`1c968e68f`; remaining rounds 2-20 are folded into combined map audit pass 35 rounds 1-19. Next free world pass is 17.
- **Files:** `DeepWell.luau` (R1-R10) and `TravelDoors.luau` (R11-R20) stay byte-identical between map and BETA.
- **World stale pins fixed:** `test_world_pass7_round12.py::test_ground_ray_flags_present` and `test_world_pass9_round16.py::test_stop_walk_and_watch_save_fallback_18` now match the real source guards without weakening their checks (`Ran 2 tests OK`).
- **Checks:** pass 35 focused tests failed first then `Ran 20 tests in 0.004s OK`; 157 existing test files mentioning `DeepWell`/`TravelDoors` `Ran 383 tests in 0.102s OK (skipped=190)`; old map and pass 16/31-34 pin checks `Ran 111 tests in 0.016s OK (skipped=9)`.
- **Open / Lock / Play:** TEST ONLY; no Studio Play bridge or PC is reachable from this cloud chat, so 0 Studio Play frames were taken and real Studio Play walk-around proof on TahaLaptop stays owed (one real proof is enough). `SAVE-LOCK.md` read only, untouched; no save, no publish; no movement rounds (Master dropped movement), no lighting pass, no HUD, pickaxe, card/NPC, Boofy read-only or protected `Pickaxe.luau` file touched. Count mirror left to the board lane.
- **Master calls:** movement passes dropped (closed through 48); BETA v794 restore dropped (stay on v828); other 4 Master decisions stay open.
"""
pathlib.Path('docs/WORLD-AUDIT-PASS16.md').write_text(world_doc, encoding='utf-8')

ledger = pathlib.Path('docs/PROOF-LEDGER.md')
s = ledger.read_text(encoding='utf-8')
anchor = '| map pass 34 | 1 |'
assert anchor in s
rows = "\n".join(f"| map pass 35 | {i} | Fault: {f} Fix: {x} Combined with world pass 16 remaining rounds. | pending | TEST ONLY |" for i, (f, x) in enumerate(ROUNDS, 1)) + "\n"
s = s.replace(anchor, rows + anchor, 1)
ledger.write_text(s, encoding='utf-8')

board = pathlib.Path('BOARD-BUFFY.md')
b = board.read_text(encoding='utf-8')
m = re.search(r'^### \[[^\]]+\] FROM: BUCK\n\n\*\*claim holds; map audit pass 35 claimed:.*?(?=^### \[)', b, re.M | re.S)
assert m, b[:300]
rest = b[m.end():]
def block(title, bullets):
    return f"### [{NOW}] FROM: BUCK\n\n**claim holds; {title}**\n\n" + "\n".join("- " + x for x in bullets) + "\n\n"
blocks = [
 block("map audit pass 35 combined map + world pass 16 close (TEST ONLY)", [
  "Pass 35 closed on the repo side: 20 fresh map/world rounds in byte-identical map+BETA `DeepWell` (R1-10) and `TravelDoors` (R11-20); world pass 16 closed by folding its remaining rounds 2-20 into pass 35 R1-19 (`docs/WORLD-AUDIT-PASS16.md`), extra R20; both world stale pins fixed cleanly in tests (`test_world_pass7_round12`, `test_world_pass9_round16`, Ran 2 tests OK); focused pass 35 failed first 20 then Ran 20 tests OK; 157 existing DeepWell/TravelDoors test files Ran 383 tests OK (skipped 190); old map and pass 16/31-34 pin checks Ran 111 tests OK (skipped 9); doc `docs/MAP-AUDIT-PASS35.md`; proofs `captures/map-audit-pass35/`; 20 `map pass 35` TEST ONLY ledger rows; no save, no publish; `SAVE-LOCK.md` read only; no movement rounds, no light pass, no HUD, pickaxe, card/NPC, Boofy read-only or protected file touched.",
  "Full suite result is noted after the close tree is committed; count mirror left to the board lane; no Studio Play bridge or PC is reachable from this cloud chat so 0 real Studio Play frames were taken and real Studio Play walk-around proof on TahaLaptop stays owed; lighting stays dim and hazy; Master calls: movement dropped, BETA v794 restore dropped, other 4 decisions open."
 ]),
 block("map audit pass 35 rounds 16-20 (TEST ONLY)", [f"R{i}: {ROUNDS[i-1][0]} {ROUNDS[i-1][1]}" for i in range(16, 21)]),
 block("map audit pass 35 rounds 11-15 (TEST ONLY)", [f"R{i}: {ROUNDS[i-1][0]} {ROUNDS[i-1][1]}" for i in range(11, 16)]),
 block("map audit pass 35 rounds 6-10 (TEST ONLY)", [f"R{i}: {ROUNDS[i-1][0]} {ROUNDS[i-1][1]}" for i in range(6, 11)]),
 block("map audit pass 35 rounds 1-5 (TEST ONLY)", [f"R{i}: {ROUNDS[i-1][0]} {ROUNDS[i-1][1]}" for i in range(1, 6)]),
]
board.write_text("".join(blocks) + rest, encoding='utf-8')

queue = pathlib.Path('plans/QUEUE-REPO.md')
q = queue.read_text(encoding='utf-8')
bullet = ("- Map audit pass 35 (combined map + world pass 16, repo side, TEST ONLY, 2026-12-18): pass 35 claimed `932ef6bee` (02:14 CST) on newest origin/main `aca44bfac`; 20 fresh map/world rounds in byte-identical map+BETA `DeepWell` (R1-10) and `TravelDoors` (R11-20), each with a test failing first (20 failures), a guard fix, a passing focused test, proof under `captures/map-audit-pass35/round-01..20`, a `map pass 35` TEST ONLY ledger row, a Central-time FROM: BUCK heading and a push to main. World pass 16 closed by folding remaining rounds 2-20 into pass 35 R1-19 (`docs/WORLD-AUDIT-PASS16.md`), extra R20; docs `docs/MAP-AUDIT-PASS35.md` and `docs/WORLD-AUDIT-PASS16.md`; both world stale pins fixed cleanly in tests (`Ran 2 tests OK`); focused pass 35 20 OK; 157 existing DeepWell/TravelDoors test files 383 OK (skipped 190); old map and pass 16/31-34 pin checks 111 OK (skipped 9); count mirror left to board lane; 0 Studio Play frames because no Studio bridge or PC is reachable from this cloud chat; no save, no publish; SAVE-LOCK, HUD, lighting, movement, pickaxe, card/NPC and Boofy read-only files untouched; TahaLaptop Play proof owed.\n")
if 'Map audit pass 35 (combined map + world pass 16' not in q:
    q = q.replace('## DONE\n\n', '## DONE\n\n' + bullet, 1)
old_now = 'and map pass **34** closed on the repo side (claim `d03493f6b` 02:01 CST, `docs/MAP-AUDIT-PASS34.md`, TEST ONLY)'
if 'map pass **35** (combined map + world pass 16)' not in q:
    assert old_now in q, 'NOW map 34 phrase missing'
    q = q.replace(old_now, old_now + ' and map pass **35** (combined with world pass 16) closed on the repo side (claim `932ef6bee` 02:14 CST, `docs/MAP-AUDIT-PASS35.md`, `docs/WORLD-AUDIT-PASS16.md`, TEST ONLY)', 1)
q, n = re.subn(r'^1\. \*\*Map audit pass 35:\*\*.*$', '1. **Map audit pass 36:** map pass 30 (`da7b01518`, `docs/MAP-AUDIT-PASS30.md`), 31 (`b55bbea7b`, `docs/MAP-AUDIT-PASS31.md`; map 5 cleared), 32 (`d43ed98ba`, `bbefb4c39`, `docs/MAP-AUDIT-PASS32.md`), 33 (`27e47935a`, `5115c85b2`, `docs/MAP-AUDIT-PASS33.md`), 34 (`d03493f6b`, `docs/MAP-AUDIT-PASS34.md`) and 35 (`932ef6bee`, `docs/MAP-AUDIT-PASS35.md`, combined with world pass 16, TEST ONLY) are closed on the repo side; pass 36 is next free. Keep the Hollow Lanterns and Lost Meridian entries on `BOARD-BOOFY.md` straight; watch the persistent Deep Hall arrival light delay, the Lost Meridian return walk and grade III seam checks. The map-wide 20-round audit plan `docs/MAP-AUDIT-R6-CLOSE.md` stays a NEXT item as `MAP-AUDIT-20` until it has real Play proof.', q, count=1, flags=re.M)
assert n == 1, 'NEXT map 35 line missing'
old3_start = '3. **World pass 16 and NPC pass 19, plus world stale pins and mirror:**'
idx = q.index(old3_start)
end = q.index('\n4. **Master decisions', idx)
new3 = '3. **World pass 17 and NPC pass 19, plus mirror:** world pass 15 is closed (`31022919f`, `docs/WORLD-AUDIT-PASS15.md`) and world pass 16 is closed on the repo side: round 1 landed (`03fc3de8a`/`1c968e68f`) and remaining rounds 2-20 folded into combined map pass 35 rounds 1-19 (`docs/WORLD-AUDIT-PASS16.md`, `docs/MAP-AUDIT-PASS35.md`, TEST ONLY); world pass 17 is next free. Both past world stale pins are fixed cleanly in tests (`test_world_pass7_round12`, `test_world_pass9_round16`) and stay green; keep `People`, `TownFolk`, `NpcTalk`, `DeepWell` and world copies byte-identical. NPC pass 18 is closed (`837b0ce52`/`9e78bdb13`, `docs/NPC-AUDIT-PASS18.md`) and NPC pass 19 round 1 landed (`419d07b67`/`690b52169`). Count mirror remains with the board lane; pass 35 did not edit the mirror.'
q = q[:idx] + new3 + q[end:]
queue.write_text(q, encoding='utf-8')
print('pass35 docs/proofs/ledger/board/queue written at', NOW)
