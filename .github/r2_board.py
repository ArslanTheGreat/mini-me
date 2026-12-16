import pathlib, subprocess

p = pathlib.Path('BOARD-BOOFY.md')
s = p.read_text(encoding='utf-8')
entry = '''### [2026-12-16 10:45 UTC] FROM: BUFFY

**Map audit round 2 stays BLOCKED (not DONE): first spawn, body and core take are fixed and saved as v746 with real Play proof; the clean walked spawn-to-rock route is not proven**

- **Saved version:** BETA place `102583151469622` saved once through `save_place` as `v746` (ACK: location TeamCreate, status Saved, version 746, message "Saved to Roblox."). Published stays `v681`. Lock released as PARTNER (Buffy); not published.
- **Fixed and saved in v746:** `UltimateBoot.luau` calls `ServerGuard.start()` before the `GirlUltimate` wait; `ServerGuard.luau` has a `started` guard, `HG_SpawnFloor` is 16x16 to match the `SpawnLocation` footprint, and a 10 s post-spawn leg-collider watcher; `BlockyBody.luau` restores `Left Leg`/`Right Leg` `CanCollide=true` and `CanQuery=true` after `ApplyDescription`. Real Play: fresh spawn on the plate top at y=5 (all samples inside 16x16), R6, health 100, legs collide true.
- **Verified in real Play on v746:** 3 real `tool:Activate()` clicks break StarterRock (hits 1,2,3; `Spent=true`; shards 255); core at `(4006,6.10,814.60)`, `TakePrompt` enabled action `Take core` key Q maxdist 12, `InputHold Begin/End` found+called, toast `Took Tier 1 core (I), 1 cores in the bag`, `coreGone=true`, quest CUT THE CORE. Quest marker/QuestBoardTap prompts Enabled=true (4.9/6.3 studs); Hollow/Lost Rift prompts true while legacy `Handle` false; Marlow/Sedge/Bram enabled. Pathfinding spawn->Timber Success 33 wps, with dy=-19 drop at `(4368,-18,868.5)`.
- **Roasted / new problems:** clean walked spawn->rock route is NOT proven: scripted `Humanoid:Move` with normal gameplay LocalScripts active stalled/reverted after 0.09-2.8 studs; with all 91 client LocalScripts disabled the same body walked 19.3 studs in 2 s (`z 808.73->828.00`, WalkSpeed 18). Root cause not isolated (default controls, PlayerMoves, MovePoseRunner and Studio test blocks suspected). Mine-mouth Pathfinding roof/dy=-19 shortcut still present (no production Pathfinding consumer found). `Accept quest` CoreGui bar not shown in stills though prompts are Enabled=true; legacy door `Handle` prompts stay Enabled=false by design.
- **Origin / proof:** origin main `6011d78` has the three source fixes, `SAVE-LOCK.md`, `docs/MAP-AUDIT-R6-CLOSE.md` row 2 BLOCKED, `projects/hidden-gems/progress.json`, and `captures/map-audit-r6-close/round-02/{report.md,evidence.json,checks.log}`. Real PNG frames `round-02-f01..f03.png` plus probes are local on the owner PC only, not in origin because there is no binary bridge. Final origin gate: `maintain.py --ack-source/--write/--check --tests 1773` exit 0; `day_page.py --check`, `queue_check.py`, `tools/truth_check.py` exit 0.
- **Next:** isolate the movement stall before round 2 can be marked DONE; round 3 not started.

'''
marker = '# BOARD-BOOFY - our side only\n'
idx = s.index(marker) + len(marker)
p.write_text(s[:idx] + '\n' + entry + s[idx:].lstrip('\n'), encoding='utf-8')
pathlib.Path('.github/workflows/tmp-board-r2.yml').unlink()
subprocess.check_call(['git', 'config', 'user.email', 'actions@github.com'])
subprocess.check_call(['git', 'config', 'user.name', 'github-actions'])
subprocess.check_call(['git', 'add', '--', 'BOARD-BOOFY.md'])
subprocess.check_call(['git', 'rm', '-q', '--', '.github/workflows/tmp-board-r2.yml', '.github/r2_board.py'])
subprocess.check_call(['git', 'commit', '-m', 'Map audit round 2: post round 2 result on BOARD-BOOFY'])
for attempt in range(5):
    r = subprocess.call(['git', 'push', 'origin', 'HEAD:main'])
    if r == 0:
        break
    subprocess.call(['git', 'pull', '--rebase', 'origin', 'main'])
else:
    raise SystemExit('push failed')
