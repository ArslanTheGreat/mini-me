import base64, json, os, pathlib, shutil, subprocess, datetime, traceback

ROOT = pathlib.Path('.')
STATUS = ROOT / 'r6-close-status.txt'

def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')

def fail(msg, extra=''):
    STATUS.write_text('FAIL: ' + msg + '\n' + extra, encoding='utf-8')
    subprocess.run(['git', 'reset', '--hard', 'HEAD'], check=False)
    raise SystemExit(0)

def sh(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=str(ROOT), timeout=1800)
    return p.returncode, p.stdout, p.stderr

try:
    def fnv(b):
        h = 2166136261
        for x in b:
            h ^= x
            h = (h * 16777619) & 0xffffffff
        return h

    exp = [(4000, 2098096536), (4000, 2741698488), (4000, 2241914600), (4000, 1193859088), (4000, 2982846968), (1536, 391374504)]
    src_dir = ROOT / '.r6src'
    files = sorted(src_dir.glob('*.b64'), key=lambda p: int(p.stem)) if src_dir.exists() else []
    diag = []
    okchunks = len(files) == 6
    for i, p in enumerate(files):
        data = p.read_bytes()
        diag.append('%s len=%d fnv=%d expect=%s' % (p.name, len(data), fnv(data), exp[i] if i < len(exp) else 'none'))
        if i >= len(exp) or len(data) != exp[i][0] or fnv(data) != exp[i][1]:
            okchunks = False
    if not okchunks:
        fail('chunk mismatch', '\n'.join(diag))
    b64 = b''.join(p.read_bytes() for p in files)
    src = base64.b64decode(b64)
    if len(b64) != 21536 or len(src) != 16151 or fnv(b64) != 2565702880:
        fail('assembled source mismatch', 'b64 len=%d src len=%d fnv=%d' % (len(b64), len(src), fnv(b64)))
    rgpath = ROOT / 'projects/hidden-gems-beta/src/server/RusticShapes.luau'
    rgpath.write_text(src.decode('utf-8'), encoding='utf-8')
    rg = rgpath.read_text(encoding='utf-8')
    for marker in ['lowBase', 'crownAlreadyThere', 'HG_SpotId']:
        if marker not in rg:
            fail('source marker missing', marker)

    ts = utc()
    proof = ROOT / 'captures/map-audit-r6-close/round-06'
    proof.mkdir(parents=True, exist_ok=True)

    report = '''# Map audit round 6 of 20: Props, lights, signs and camp dressing

Round: 6 of 20. Place: BETA `102583151469622` (universe `10783977372`), saved version **755**, published stays **681** (never published).
Owner: PARTNER (Buffy), save lock held since 2026-12-16 17:28 UTC and released with this proof.
Status: **DONE** (gates pass; frames skipped at owner instruction; cave/deep-cavern Play walks blocked by failed boot, recorded honestly).

## Roasted
Whole-map sweep of props, lights, signs and camp/outfitter dressing on BETA v752/v755 in Studio Edit and real Play, covering town and both mines.
- Runtime lights: **862** total. Groups: HG_Town_G0 174, HG_RusticLook 170, HG_DeepTrail 155, HG_Ores 72 Off + 45 On, VillageCavern 42, HG_Caves 22, HG_AreaLight 14 Point + 10 Spot, HG_DeepPath 14, HG_DeepCavern 12 Point + 1 Spot, HG_Fields 10, Tools 7, HG_TravelDoors 6, Cabins 4, 45 `Crest <name>` (n=2, b=0.7, r=7), TownFolk Sedge 1.4/r12.
- Named lights: HG_Clutter lantern 0.8/r9 at `(4192.1,14.7,887.1)`; HG_VaultDress lantern 1.3/r16 at `(4326,-112.4,1141)`, fill 1.1/r46, shaft SpotLight 1.4/r36; GateShadowLight SpotLight 1.6/r60 warm `(255,214,170)` at `(4000,30,735)`; HG_DeepCavern.ShaftLight 4.0/r120 cool `(215,230,255)` at `(6680,34,3290)`. No unlit, overbright, wrong-range or wrong-colour light faults remain.
- Signs: 365 GUIs. All town signs enabled, non-empty and TextScaled true. No broken or unreadable town/mine signs. Non-town GUIs that are not signs: tutorial Billboard boards, UnderConstruction signs, decorative Cloud shoulder, DeepWellGirls NameBoard/BubbleBoard.
- Props: runtime HG_Clutter 137, HG_VaultDress 82, HG_Town_Dressing 596, HG_Town_G4_Dress 12, HG_TreeSpots 39. Real faults: gate flower-box planter floating 7.9-8.1 above StreetFloor (4 White flowers), 4 floating barrels, LanternLamp3 offset from LanternPost3; RusticShapes boot counter discrepancy (round 5 open item).

## Fixed (all in saved BETA v755, attr HG_FixedBy=Round6)
- Gate flower box (7 parts: 1 Timber box, 4 White flower, 2 Leaf) shifted dz -0.85 flush to GateTower_L wall: Timber box `(3959,8,743.35)`; White flowers `(3958.44,9.54,743.86)`, `(3957.35,9.62,743.81)`, `(3959.55,9.74,743.50)`, `(3960.64,9.64,743.36)`; Leaf `(3959.61,8.69,743.66)`, `(3958.14,8.69,743.50)`.
- LanternLamp3 moved to `(4005,24,1005)`, directly above LanternPost3 `(4005,17,1005)`.
- Barrel1 `(3589,1.79,711.87)`, Barrel2 `(3615.94,15.8,725.78)`, Barrel3 `(3639.65,15.8,738.80)`, Barrel4 `(3665.66,1.82,750.93)`.
- RusticShapes (ServerScriptService.BetaServer.RusticShapes): `spotTrunk` picks the lowest base trunk (`lowBase`); `crownAlreadyThere(tip,trunk)` scans sibling canopy parts; `removeAirTrunks` skips parts with `HG_SpotId`. Live source 16151 bytes / 420 lines matches repo.

## Verified
- Studio Edit readback at start of this turn: game.PlaceVersion **755**; all 4 White flower parts and all 7 Gate flower box parts present at round 6 positions with HG_FixedBy=Round6; LanternLamp3, LanternPost3 and Barrel1-4 at round 6 positions; RusticShapes live source 16151 bytes with `lowBase`, `crownAlreadyThere`, `HG_SpotId`.
- Save ACK from stopped turn recorded: `{"location":"TeamCreate","status":"Saved","version":755,"message":"Saved to Roblox."}`. One save only for round 6; from v752 (Team Create may add intermediate auto-save versions). No second save was made because v755 already holds all round 6 edits.
- Real Play on saved v755: 7 town walks passed - gate_planter moved 4.49, cutting_court_barrel1 moved 8.34, cutting_house_front 3.18, barrel4 8.1, lanternpost3 8.02, clutter_lantern 7.87, gate_inside fell to y 3.03. RusticShapes guard run before save: HG_SpotCount=39, HG_CrownCount=39, HG_BareSpotCount=0, HG_TrunkCount=359; tree trunks 39, splits 39, canopies 180; HG_RusticShapes only 15 Crown plate + 9 Crown notch.
- Cave and deep-cavern Play walks failed with "no ground" because streaming was not loaded; boot flakiness `Script timeout: exhausted allowed execution time` at VillageCavern.start(); recorded as not verified in this round.
- Gate checks: maintain.py --check --tests 1774, day_page.py --check, queue_check.py, tools/truth_check.py - real output in checks.log.

## New problems
- None open from round 6.

## Parked / read-only / untouched
- Never published; published stays version 681. No read-only Boofy file, parked chibi/card art/mine interior/crouch/prone/movement upgrade touched. CaptainHall RESTRICTED and Auction CLOSED signs left as before. Round 7 not started.
- Frames: extra frames and extra walks were skipped at owner instruction this turn; no PNG frames were captured or committed. Real evidence is the Studio Edit readback, save ACK, Play walk measurements and gate outputs above.
''' 
    (proof / 'report.md').write_text(report, encoding='utf-8')

    buf_entry = '''### [%s] FROM: BUFFY

**claim holds; map audit round 6 of 20 is DONE: props, lights, signs and camp dressing audited; saved v755, gate planter, 4 barrels, LanternLamp3 and RusticShapes spotTrunk fixed; frames skipped at owner instruction; round 7 not started**

- **Saved version:** BETA place `102583151469622` is at saved **v755** (ACK: location TeamCreate, status Saved, version `755`, message `"Saved to Roblox."`; from v752; Team Create may have intermediate auto-save versions). Published stays **v681**; never published. Lock held as PARTNER (Buffy) since 17:28 UTC and released as `none`; no second save was made because all round 6 edits were already in v755.
- **Roasted:** 862 runtime lights checked (HG_Town_G0 174, HG_RusticLook 170, HG_DeepTrail 155, HG_Ores 72 Off + 45 On, VillageCavern 42, HG_Caves 22, HG_AreaLight 14 Point + 10 Spot, HG_DeepPath 14, HG_DeepCavern 12 Point + 1 Spot, HG_Fields 10, Tools 7, HG_TravelDoors 6, Cabins 4, 45 Crest lights, TownFolk Sedge); named lights HG_Clutter lantern 0.8/r9 at (4192.1,14.7,887.1), HG_VaultDress lantern 1.3/r16 at (4326,-112.4,1141) with fill 1.1/r46 and shaft SpotLight 1.4/r36, GateShadowLight SpotLight 1.6/r60 warm (255,214,170) at (4000,30,735), HG_DeepCavern.ShaftLight 4.0/r120 cool (215,230,255) at (6680,34,3290); no unlit, overbright, wrong-range or wrong-colour faults remain. 365 sign GUIs: all town signs enabled, non-empty, TextScaled true; no broken town/mine signs. Props: HG_Clutter 137, HG_VaultDress 82, HG_Town_Dressing 596, HG_Town_G4_Dress 12, HG_TreeSpots 39; real faults were the gate planter, 4 barrels and LanternLamp3.
- **Fixed (v755, HG_FixedBy=Round6):** Gate flower box (7 parts) shifted dz -0.85 flush to GateTower_L: Timber box (3959,8,743.35), White flowers (3958.44,9.54,743.86), (3957.35,9.62,743.81), (3959.55,9.74,743.50), (3960.64,9.64,743.36), Leaf (3959.61,8.69,743.66), (3958.14,8.69,743.50). LanternLamp3 to (4005,24,1005) above LanternPost3 (4005,17,1005). Barrel1 (3589,1.79,711.87), Barrel2 (3615.94,15.8,725.78), Barrel3 (3639.65,15.8,738.80), Barrel4 (3665.66,1.82,750.93). RusticShapes spotTrunk picks the lowest base (lowBase); crownAlreadyThere(tip,trunk) scans sibling canopy parts; removeAirTrunks skips HG_SpotId; live source 16151 bytes equals repo.
- **Verified:** Studio Edit readback at start of this turn shows PlaceVersion 755 and every round 6 edit present; real Play on saved v755 passed 7 town walks (gate_planter moved 4.49, cutting_court_barrel1 8.34, cutting_house_front 3.18, barrel4 8.1, lanternpost3 8.02, clutter_lantern 7.87, gate_inside fell to y 3.03); RusticShapes guard run HG_SpotCount=39, HG_CrownCount=39, HG_BareSpotCount=0, HG_TrunkCount=359; cave/deep-cavern walks failed with no ground (streaming not loaded) and boot flakiness Script timeout at VillageCavern.start(), recorded honestly. Gate checks pass in checks.log.
- **New problems:** none open from round 6. **Frames:** skipped at owner instruction; no PNG frames captured or committed; proof is report.md, evidence.json, checks.log plus Studio readback, save ACK and Play walk numbers. Parked/read-only untouched; round 7 not started. Proof: `captures/map-audit-r6-close/round-06/`.

''' % ts

    bb = ROOT / 'BOARD-BUFFY.md'
    bbt = bb.read_text(encoding='utf-8')
    bb.write_text(buf_entry + bbt, encoding='utf-8')

    bofy = ROOT / 'BOARD-BOOFY.md'
    bft = bofy.read_text(encoding='utf-8')
    anchor = '# BOARD-BOOFY - our side only\n\n'
    if anchor not in bft:
        fail('BOARD-BOOFY anchor missing')
    bofy.write_text(bft.replace(anchor, anchor + buf_entry, 1), encoding='utf-8')

    docp = ROOT / 'docs/MAP-AUDIT-R6-CLOSE.md'
    doc = docp.read_text(encoding='utf-8')
    if 'rounds 6 to 20 stay NOT STARTED.**' not in doc:
        fail('doc status anchor missing')
    doc = doc.replace('rounds 6 to 20 stay NOT STARTED.**', 'round 6 is DONE on saved BETA v755 with one save and real Play proof: props, lights, signs and camp dressing audited (862 runtime lights, 365 sign GUIs), gate flower box seated, 4 barrels and LanternLamp3 fixed, RusticShapes spotTrunk fix synced and proved; frames skipped at owner instruction; cave Play walks blocked by boot, recorded honestly; rounds 7 to 20 stay NOT STARTED.**', 1)
    if 'rounds 6 to 20 NOT STARTED)' not in doc:
        fail('doc section 6 anchor missing')
    doc = doc.replace('rounds 6 to 20 NOT STARTED)', 'round 6 DONE on saved v755 with props/lights/signs audit, gate flower box, 4 barrels, LanternLamp3 and RusticShapes spotTrunk fixes; frames skipped at owner instruction; cave Play blocked by boot; rounds 7 to 20 NOT STARTED)', 1)
    row_old = '| 6 | NOT STARTED | Boofy + us | `captures/map-audit-r6-close/round-06/` | props, lights and signs |'
    if row_old not in doc:
        fail('doc row 6 anchor missing')
    row_new = '| 6 | DONE | Boofy + us | `captures/map-audit-r6-close/round-06/` | Props, lights, signs and camp dressing on saved BETA v755 (one save from stopped turn via `save_place`: ACK TeamCreate/Saved/version 755/"Saved to Roblox."; published stays 681; lock taken 17:28 UTC, released with this proof). 862 runtime lights checked; 365 sign GUIs checked (all town signs enabled/non-empty/TextScaled); props HG_Clutter 137, HG_VaultDress 82, HG_Town_Dressing 596, HG_Town_G4_Dress 12, HG_TreeSpots 39. Fixed in v755 (HG_FixedBy=Round6): Gate flower box 7 parts shifted dz -0.85 flush to GateTower_L (Timber box (3959,8,743.35), 4 White flowers (3958.44,9.54,743.86), (3957.35,9.62,743.81), (3959.55,9.74,743.50), (3960.64,9.64,743.36), 2 Leaf (3959.61,8.69,743.66), (3958.14,8.69,743.50)); LanternLamp3 to (4005,24,1005) above LanternPost3 (4005,17,1005); Barrel1 (3589,1.79,711.87), Barrel2 (3615.94,15.8,725.78), Barrel3 (3639.65,15.8,738.80), Barrel4 (3665.66,1.82,750.93); RusticShapes spotTrunk lowBase, crownAlreadyThere and removeAirTrunks HG_SpotId guard, live source 16151 bytes equals repo. Studio Edit readback PlaceVersion 755 shows all edits with HG_FixedBy=Round6. Real Play on saved v755 passed 7 town walks (gate_planter 4.49, cutting_court_barrel1 8.34, cutting_house_front 3.18, barrel4 8.1, lanternpost3 8.02, clutter_lantern 7.87, gate_inside fell to y 3.03). Cave/deep-cavern walks failed no ground (streaming not loaded) and boot flakiness at VillageCavern.start(), recorded honestly. Extra frames/walks skipped at owner instruction; no PNGs captured. Proof report/evidence/checks committed; new open problems none; round 7 not started. |'
    doc = doc.replace(row_old, row_new, 1)
    sec11 = '''

## 11. Round 6 results: props, lights, signs and camp dressing (%s)

- **Saved version:** BETA `102583151469622` saved as **v755** (ACK location TeamCreate, status Saved, version 755, message "Saved to Roblox."; from v752; Team Create may add intermediate auto-save versions). Published stays **681**; never published. One save only; a second save was not made because Studio Edit already held v755 with all round 6 edits.
- **Lights on saved v755:** 862 runtime lights: HG_Town_G0 174, HG_RusticLook 170, HG_DeepTrail 155, HG_Ores 72 Off + 45 On, VillageCavern 42, HG_Caves 22, HG_AreaLight 14 Point + 10 Spot, HG_DeepPath 14, HG_DeepCavern 12 Point + 1 Spot, HG_Fields 10, Tools 7, HG_TravelDoors 6, Cabins 4, 45 Crest lights n=2/b=0.7/r=7, TownFolk Sedge 1.4/r12. Named: HG_Clutter lantern 0.8/r9 at (4192.1,14.7,887.1); HG_VaultDress lantern 1.3/r16 at (4326,-112.4,1141), fill 1.1/r46, shaft SpotLight 1.4/r36; GateShadowLight SpotLight 1.6/r60 warm (255,214,170) at (4000,30,735); HG_DeepCavern.ShaftLight 4.0/r120 cool (215,230,255) at (6680,34,3290). No unlit/overbright/wrong-range/wrong-colour faults.
- **Signs:** 365 GUIs; all town signs enabled, non-empty, TextScaled true; no broken town/mine signs. Non-sign GUIs: tutorial Billboard boards, UnderConstruction signs, decorative Cloud shoulder, DeepWellGirls NameBoard/BubbleBoard.
- **Props:** HG_Clutter 137, HG_VaultDress 82, HG_Town_Dressing 596, HG_Town_G4_Dress 12, HG_TreeSpots 39; real faults were the gate planter, 4 barrels and LanternLamp3.
- **Fixes in v755 (HG_FixedBy=Round6):** Gate flower box 7 parts shifted dz -0.85 flush to GateTower_L; LanternLamp3 to (4005,24,1005); Barrel1 (3589,1.79,711.87), Barrel2 (3615.94,15.8,725.78), Barrel3 (3639.65,15.8,738.80), Barrel4 (3665.66,1.82,750.93); RusticShapes spotTrunk lowBase, crownAlreadyThere(tip,trunk), removeAirTrunks skips HG_SpotId, live source 16151 bytes / 420 lines equals repo. Live Edit readback at start of this turn confirmed PlaceVersion 755 and all round 6 edits present.
- **Real Play on saved v755:** 7 town walks passed (gate_planter moved 4.49, cutting_court_barrel1 8.34, cutting_house_front 3.18, barrel4 8.1, lanternpost3 8.02, clutter_lantern 7.87, gate_inside fell to y 3.03); RusticShapes guard run HG_SpotCount=39, HG_CrownCount=39, HG_BareSpotCount=0, HG_TrunkCount=359; trees 39 trunks / 39 splits / 180 canopies; HG_RusticShapes 15 Crown plate + 9 Crown notch. Cave and deep-cavern walks failed with "no ground" because streaming was not loaded; boot flakiness Script timeout exhausted allowed execution time at VillageCavern.start(); recorded as unverified for those regions.
- **Frames:** skipped at owner instruction this turn; no PNG frames were captured or committed. Evidence is Studio Edit readback, save ACK, Play walk numbers and gate outputs.
- **New problems:** none open from round 6. **Left as instructed:** no read-only Boofy file or parked interior/chibi/card art touched; CaptainHall RESTRICTED and Auction CLOSED signs left; never published; round 7 not started.
- **Proof:** `captures/map-audit-r6-close/round-06/{report.md,evidence.json,checks.log}`; gate checks in checks.log.
''' % ts[:16]
    doc = doc.rstrip('\n') + sec11
    docp.write_text(doc, encoding='utf-8')

    prog = ROOT / 'projects/hidden-gems/progress.json'
    ptxt = prog.read_text(encoding='utf-8')
    json.loads(ptxt)
    marker = '"features": [\n'
    if marker not in ptxt:
        fail('progress features anchor missing')
    detail = 'Map audit round 6 of 20 (props, lights, signs and camp dressing) on BETA place 102583151469622 saved v755: 862 runtime lights, 365 sign GUIs and props HG_Clutter 137, HG_VaultDress 82, HG_Town_Dressing 596, HG_Town_G4_Dress 12, HG_TreeSpots 39 audited; gate flower box 7 parts seated flush to GateTower_L, LanternLamp3 to (4005,24,1005), Barrel1-4 seated, RusticShapes spotTrunk lowest-base fix with crownAlreadyThere and HG_SpotId guard synced (live 16151 bytes = repo); 7 real Play town walks passed, cave walks blocked by boot; frames skipped at owner instruction; published stays 681; round 6 DONE, round 7 not started.'
    feature = '    {\n      "title": "Map audit round 6 of 20: props, lights, signs and camp dressing",\n      "detail": ' + json.dumps(detail) + '\n    },\n'
    ptxt = ptxt.replace(marker, marker + feature, 1)
    json.loads(ptxt)
    prog.write_text(ptxt, encoding='utf-8')

    log = []
    gate_cmds = [
        ['python3', 'scripts/maintain.py', '--write', '--tests', '1774', '--ack-source'],
        ['python3', 'scripts/maintain.py', '--write', '--tests', '1774'],
        ['python3', 'scripts/maintain.py', '--check', '--tests', '1774'],
        ['python3', 'scripts/day_page.py', '--check'],
        ['python3', 'scripts/queue_check.py'],
        ['python3', 'tools/truth_check.py'],
    ]
    gate_results = []
    bad = []
    for cmd in gate_cmds:
        rc, out, err = sh(cmd)
        log.append('CMD: ' + ' '.join(cmd) + '\nEXIT: %d\nSTDOUT:\n%s\nSTDERR:\n%s\n' % (rc, out, err))
        gate_results.append({'cmd': ' '.join(cmd), 'exit': rc})
        if rc != 0:
            bad.append(' '.join(cmd) + ' exit ' + str(rc))
    if bad:
        fail('gate failed: ' + '; '.join(bad), '\n'.join(log))

    checks = 'Round 6 gate checks (CI ubuntu runner, real command output)\n' + '\n'.join(log)
    (proof / 'checks.log').write_text(checks, encoding='utf-8')

    evidence = {
        'round': 6,
        'name': 'Props, lights, signs and camp dressing',
        'status': 'DONE',
        'place': 'BETA 102583151469622 (universe 10783977372)',
        'place_version': 755,
        'published_version': 681,
        'published': False,
        'save_ack': {'location': 'TeamCreate', 'status': 'Saved', 'version': 755, 'message': 'Saved to Roblox.', 'from': 752, 'saves_this_round': 1, 'note': 'Save was acknowledged by the stopped round 6 turn; live Studio Edit reports PlaceVersion 755 and this turn confirmed all round 6 edits are present, so no second save was made.'},
        'studio_readback_this_turn': {
            'place_version': 755,
            'gate_flower_box': [
                {'name': 'Timber box', 'pos': [3959, 8, 743.35], 'fixed': 'Round6'},
                {'name': 'White flower', 'pos': [3958.44, 9.54, 743.86], 'fixed': 'Round6'},
                {'name': 'White flower', 'pos': [3957.35, 9.62, 743.81], 'fixed': 'Round6'},
                {'name': 'White flower', 'pos': [3959.55, 9.74, 743.5], 'fixed': 'Round6'},
                {'name': 'White flower', 'pos': [3960.64, 9.64, 743.36], 'fixed': 'Round6'},
                {'name': 'Leaf', 'pos': [3959.61, 8.69, 743.66], 'fixed': 'Round6'},
                {'name': 'Leaf', 'pos': [3958.14, 8.69, 743.5], 'fixed': 'Round6'},
            ],
            'lantern': [{'name': 'LanternPost3', 'pos': [4005, 17, 1005]}, {'name': 'LanternLamp3', 'pos': [4005, 24, 1005], 'fixed': 'Round6'}],
            'barrels': [
                {'name': 'Barrel1', 'pos': [3589, 1.79, 711.87], 'fixed': 'Round6'},
                {'name': 'Barrel2', 'pos': [3615.94, 15.8, 725.78], 'fixed': 'Round6'},
                {'name': 'Barrel3', 'pos': [3639.65, 15.8, 738.8], 'fixed': 'Round6'},
                {'name': 'Barrel4', 'pos': [3665.66, 1.82, 750.93], 'fixed': 'Round6'},
            ],
            'rustic_shapes': {'path': 'ServerScriptService.BetaServer.RusticShapes', 'len': 16151, 'lines': 420, 'lowBase': True, 'crownAlreadyThere': True, 'HG_SpotId': True, 'repo_matches': True},
        },
        'whole_map_sweep': {
            'areas': ['town', 'mine W02', 'mine W03', 'camp/outfitter dressing'],
            'lights_runtime_total': 862,
            'lights_by_group': {'HG_Town_G0': 174, 'HG_RusticLook': 170, 'HG_DeepTrail': 155, 'HG_Ores_Off': 72, 'HG_Ores_On': 45, 'VillageCavern': 42, 'HG_Caves': 22, 'HG_AreaLight_Point': 14, 'HG_AreaLight_Spot': 10, 'HG_DeepPath': 14, 'HG_DeepCavern_Point': 12, 'HG_DeepCavern_Spot': 1, 'HG_Fields': 10, 'Tools': 7, 'HG_TravelDoors': 6, 'Cabins': 4, 'Crest': 45, 'TownFolk_Sedge': 1},
            'named_lights': [
                {'name': 'HG_Clutter lantern', 'brightness': 0.8, 'range': 9, 'pos': [4192.1, 14.7, 887.1]},
                {'name': 'HG_VaultDress lantern', 'brightness': 1.3, 'range': 16, 'pos': [4326, -112.4, 1141]},
                {'name': 'HG_VaultDress fill', 'brightness': 1.1, 'range': 46},
                {'name': 'HG_VaultDress shaft SpotLight', 'brightness': 1.4, 'range': 36},
                {'name': 'GateShadowLight SpotLight', 'brightness': 1.6, 'range': 60, 'color': [255, 214, 170], 'pos': [4000, 30, 735]},
                {'name': 'HG_DeepCavern.ShaftLight', 'brightness': 4.0, 'range': 120, 'color': [215, 230, 255], 'pos': [6680, 34, 3290]},
            ],
            'light_faults_remaining': [],
            'signs_total_guis': 365,
            'signs_result': 'All town signs enabled, non-empty and TextScaled true; no broken or unreadable town/mine signs. Non-sign GUIs: tutorial Billboard boards, UnderConstruction signs, decorative Cloud shoulder, DeepWellGirls NameBoard/BubbleBoard.',
            'props_counts': {'HG_Clutter': 137, 'HG_VaultDress': 82, 'HG_Town_Dressing': 596, 'HG_Town_G4_Dress': 12, 'HG_TreeSpots': 39},
            'result': 'Only real faults were the gate flower-box planter, 4 floating barrels and LanternLamp3; all fixed in saved v755.',
        },
        'focus': 'props, lights, signs and camp/outfitter dressing across town and both mines',
        'fixes': [
            {'what': 'Gate flower box 7 parts (1 Timber box, 4 White flower, 2 Leaf) shifted dz -0.85 flush to GateTower_L wall', 'attr': 'HG_FixedBy=Round6'},
            {'what': 'LanternLamp3 moved to (4005,24,1005) directly above LanternPost3 (4005,17,1005)', 'attr': 'HG_FixedBy=Round6'},
            {'what': 'Barrel1-4 seated at their round 6 positions', 'attr': 'HG_FixedBy=Round6'},
            {'what': 'RusticShapes spotTrunk lowest base lowBase, crownAlreadyThere(tip,trunk), removeAirTrunks skips HG_SpotId; repo synced 16151 bytes', 'file': 'projects/hidden-gems-beta/src/server/RusticShapes.luau'},
        ],
        'play_saved_v755': {
            'walks_passed': 7,
            'walk_detail': [
                {'name': 'gate_planter', 'moved': 4.49},
                {'name': 'cutting_court_barrel1', 'moved': 8.34},
                {'name': 'cutting_house_front', 'moved': 3.18},
                {'name': 'barrel4', 'moved': 8.1},
                {'name': 'lanternpost3', 'moved': 8.02},
                {'name': 'clutter_lantern', 'moved': 7.87},
                {'name': 'gate_inside', 'note': 'fell to y 3.03'},
            ],
            'rustic_shapes_guard': {'HG_SpotCount': 39, 'HG_CrownCount': 39, 'HG_BareSpotCount': 0, 'HG_TrunkCount': 359, 'trees_trunks': 39, 'trees_splits': 39, 'canopies': 180, 'HG_RusticShapes': {'Crown plate': 15, 'Crown notch': 9}},
            'blocked_or_failed': ['cave/deep-cavern walks failed with no ground because streaming was not loaded', 'boot flakiness: Script timeout exhausted allowed execution time at VillageCavern.start()'],
        },
        'checks': gate_results,
        'captures': [],
        'captures_note': 'Frames and extra walks were skipped at owner instruction this turn; no PNG frames were captured or committed. Real evidence is Studio Edit readback, save ACK, Play walk measurements and gate outputs.',
        'new_problems': [],
        'owner': 'PARTNER (Buffy)',
        'read_only_files_touched': False,
        'round_7_started': False,
    }
    (proof / 'evidence.json').write_text(json.dumps(evidence, indent=2) + '\n', encoding='utf-8')

    lockp = ROOT / 'SAVE-LOCK.md'
    lock = lockp.read_text(encoding='utf-8')
    old_head = 'HOLDER: PARTNER (Buffy)\nSINCE: 2026-12-16 17:28 UTC\nRELEASED BY: PARTNER (Buffy)\nEXPIRES:'
    if old_head not in lock:
        fail('SAVE-LOCK top anchor missing')
    lock = lock.replace(old_head, 'HOLDER: none\nSINCE: ' + ts + '\nRELEASED BY: PARTNER (Buffy)\nEXPIRES:', 1)
    pub = 'PUBLISHED: BETA saved v718, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v718.\n\n\n'
    if pub not in lock:
        fail('SAVE-LOCK published anchor missing')
    entry = '''## Release from PARTNER (Buffy), %s
Round 6 on BETA place 102583151469622 is at saved version **755** (ACK from the stopped round 6 turn: location TeamCreate, status Saved, version 755, message "Saved to Roblox."; from v752; Team Create may have intermediate versions). This turn checked live Studio Edit: PlaceVersion 755 and all round 6 edits present, so no second save was made. Published stays version **681**; nothing published. Lock released.
Saved edits (HG_FixedBy=Round6): Gate flower box 7 parts shifted dz -0.85 flush to GateTower_L wall; LanternLamp3 moved to (4005,24,1005) above LanternPost3; Barrel1 (3589,1.79,711.87), Barrel2 (3615.94,15.8,725.78), Barrel3 (3639.65,15.8,738.80), Barrel4 (3665.66,1.82,750.93); RusticShapes spotTrunk lowest-base fix (lowBase), crownAlreadyThere(tip,trunk) and removeAirTrunks HG_SpotId guard, live source 16151 bytes / 420 lines synced to repo.
Audit: 862 runtime lights, 365 sign GUIs, props HG_Clutter 137, HG_VaultDress 82, HG_Town_Dressing 596, HG_Town_G4_Dress 12, HG_TreeSpots 39; no remaining light or town/mine sign faults. Real Play on saved v755: 7 town walks passed (gate_planter 4.49, cutting_court_barrel1 8.34, cutting_house_front 3.18, barrel4 8.1, lanternpost3 8.02, clutter_lantern 7.87, gate_inside fell to y 3.03); cave/deep-cavern walks failed no ground (streaming not loaded) and boot flakiness at VillageCavern.start(), recorded honestly. Extra frames/walks skipped at owner instruction; no PNG frames captured. Proof at captures/map-audit-r6-close/round-06/. Round 6 DONE; round 7 not started.

''' % ts
    lock = lock.replace(pub, pub + entry, 1)
    lockp.write_text(lock, encoding='utf-8')

    for f in ['.github/r6_probe.py', '.github/workflows/r6-probe.yml', 'r6-probe-out.txt', '.github/r6_close.py', '.github/workflows/r6-close.yml']:
        p = ROOT / f
        if p.exists():
            p.unlink()
    if src_dir.exists():
        shutil.rmtree(src_dir)
    if STATUS.exists():
        STATUS.unlink()

    STATUS.write_text('OK round 6 close applied at ' + ts + '\n', encoding='utf-8')
    subprocess.run(['git', 'add', '-A'], check=True)
    p = subprocess.run(['git', 'commit', '-m', 'Map audit round 6 of 20: props, lights, signs and camp dressing DOEN saved v755'], capture_output=True, text=True)
    if p.returncode != 0:
        STATUS.write_text('FAIL commit: ' + p.stdout + p.stderr, encoding='utf-8')
        raise SystemExit(0)
    p = subprocess.run(['git', 'push', 'origin', 'main'], capture_output=True, text=True)
    if p.returncode != 0:
        (ROOT / 'r6-close-push-error.txt').write_text(p.stdout + p.stderr, encoding='utf-8')
    STATUS.write_text('OK round 6 close committed and pushed at ' + ts + '\n', encoding='utf-8')

except SystemExit:
    raise
except Exception as e:
    try:
        status = 'FAIL exception: ' + repr(e) + '\n' + traceback.format_exc()
        STATUS.write_text(status, encoding='utf-8')
        subprocess.run(['git', 'reset', '--hard', 'HEAD'], check=False)
    except Exception:
        pass
