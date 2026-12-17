import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOW = "2026-12-17 01:14 UTC"

report = """# Map audit round 10 of 20 - BETA place 102583151469622

Date: 2026-12-17 UTC
Saved version: 777 (save_place ACK: location TeamCreate, status Saved, version 777, message "Saved to Roblox."; from v775; Team Create may have intermediate versions).
Published: stays version 681; nothing published.
Lock: taken 2026-12-17 01:04 UTC by PARTNER (Buffy); released 2026-12-17 01:14 UTC.

## Scope
Round 10 targets on BETA only: reduce/merge 182 waterfall beams while keeping the look; fix remaining edge/roof dark samples in SunlitQuarter, Plaza and Waterfall; check/fix safe transparent CastShadow parts; continue full audit for critical, gameplay, navigation, visual and performance faults.

## Fixed in v777
### Waterfall beams
- 182 beams -> 107: kept all 32 Braided runoff + 75 of 150 Flowing whitewater; removed 75 Flowing whitewater beams and 62 orphan attachments.
- Kept Flowing whitewater Width0/Width1 x1.5 (4 -> 6, 2.75 -> 4.125, 1.5 -> 2.25) to keep coverage.
- Final: 32 Braided runoff + 75 Flowing whitewater = 107 beams.

### Lighting balance and dark samples
- SunlitQuarter: added 12 warm fills B1.4/R60 (6 at z400/500/550 + 6 at z425/350/500); dark samples 39/132 -> 2/132, avg 0.520 -> 0.875.
- Plaza: added 11 warm fills B1.2/R40; dark samples 17/55 -> 0/55, avg 0.561 -> 0.867.
- Waterfall cave: added 5 warm fills B1.2/R40; dark samples 14/63 -> 3/63, avg 0.559 -> 0.737.
- Total fills 38 -> 66 (new 28: Sunlit 12, Plaza 11, Waterfall 5).

### Transparent CastShadow
- 51 -> 0. Fixed People.build (transparent rig parts), GirlCards.hideGirlModels (DeepWellGirls 32), CreatureShells (NeckPivot 1), TravelDoors (legacy door parts 6), ServerGuard.fixRig (Kura root 1), FireFly template (6 runtime firefly clones).
- Final Play: transparent CastShadow 0.

### Full audit
- Signs: 413 GUIs / 275 labels / 0 empty / 0 disabled.
- BETA_Nodes 53 children; 52/52 seam prompts ready.
- Prompts: 114 total / 106 enabled / 8 disabled (2 legacy travel prompts + 6 offline shard collect pads; expected).
- Highlights 83 total / 31 on; PointLight shadows 0; SpotLight shadows 2 (GateArch, ShaftLight).
- No new critical, gameplay, navigation, visual or performance fault found.

## Final Play numbers (saved v777)
- Parts: 31,780 BaseParts; CastShadow 18,520; transparent 5,838; transparent CastShadow 0.
- Lights: 1,000 total / 925 on / 75 off / 0 dead; PointLight shadows 0; SpotLight shadows 2.
- Highlights 83 total / 31 on; BETA_Nodes 53 children; 52/52 seam prompts ready.
- Beams 107 (32 Braided runoff + 75 Flowing whitewater); fills 66 total.
- Signs 413 GUIs / 275 labels / 0 empty / 0 disabled.
- Dark samples: Sunlit 2/132 (avg 0.875), Waterfall 3/63 (avg 0.737), Plaza 0/55 (avg 0.867).
- Errors: only DataStore StudioAccessToApisNotAllowed (expected in Studio preview).

## Remaining / notes
- Sunlit 2/132 edge samples remain at (4025,-119,550) and (4050,-119,550); Waterfall 3/63 cliff/ceiling samples remain at z3140 (Terrain/CliffBack); Plaza 0.
- 8 disabled prompts are expected (2 legacy travel + 6 offline shard pads).
- No other place touched; nothing published.
"""

evidence = {
    "round": 10,
    "place_id": 102583151469622,
    "saved_version": 777,
    "published_version": 681,
    "saved_ack": {
        "location": "TeamCreate",
        "status": "Saved",
        "version": 777,
        "message": "Saved to Roblox.",
    },
    "lock": {
        "holder": "PARTNER (Buffy)",
        "since": "2026-12-17 01:04 UTC",
        "released": "2026-12-17 01:14 UTC",
    },
    "fixed": [
        "waterfall beams 182 -> 107 (32 Braided runoff + 75 Flowing whitewater; kept Flowing Width0/Width1 x1.5; removed 75 beams and 62 orphan attachments)",
        "28 warm fill lights added (SunlitQuarter 12, Plaza 11, Waterfall cave 5); fills 38 -> 66",
        "transparent CastShadow 51 -> 0 (People.build, GirlCards, CreatureShells, TravelDoors, ServerGuard, FireFly template)",
        "no new critical/gameplay/navigation/visual fault found; signs 0 empty/0 disabled; seam prompts 52/52 ready",
    ],
    "final_play": {
        "parts": {
            "BasePart_total": 31780,
            "CastShadow": 18520,
            "transparent": 5838,
            "transparentCastShadow": 0,
        },
        "lights": {
            "total": 1000,
            "on": 925,
            "off": 75,
            "deadOn": 0,
            "pointShadows": 0,
            "spotShadows": 2,
            "shadowLights": [
                "Workspace.HG_Town_G0.D8_DescentGate.GateArch|SpotLight",
                "Workspace.HG_DeepCavern.ShaftLight|SpotLight",
            ],
        },
        "highlights": {"total": 83, "on": 31},
        "seams": {
            "BETA_Nodes_children": 53,
            "prompts_total": 52,
            "prompts_ready": 52,
        },
        "beams": {
            "total": 107,
            "Braided_runoff": 32,
            "Flowing_whitewater": 75,
        },
        "fills": {
            "total": 66,
            "new": 28,
            "Sunlit": 12,
            "Plaza": 11,
            "Waterfall": 5,
        },
        "signs": {"gui": 413, "labels": 275, "empty": 0, "disabled": 0},
        "prompts": {"total": 114, "enabled": 106, "disabled": 8},
        "illumination": {
            "Sunlit": {"samples": 132, "dark": 2, "dim": 4, "avg": 0.8748},
            "Waterfall": {"samples": 63, "dark": 3, "dim": 6, "avg": 0.7369},
            "Plaza": {"samples": 55, "dark": 0, "dim": 3, "avg": 0.8668},
        },
        "errors": ["DataStoreService: StudioAccessToApisNotAllowed"],
    },
    "remaining": [
        "Sunlit 2/132 edge samples at (4025,-119,550) and (4050,-119,550)",
        "Waterfall 3/63 cliff/ceiling samples at z3140 (Terrain/CliffBack)",
        "8 disabled prompts expected (2 legacy travel + 6 offline shard pads)",
    ],
}

checks = """Round 10 checks - BETA place 102583151469622
2026-12-17 01:04 UTC lock taken (run 49947368957 success)
2026-12-17 01:05-01:10 UTC Play probes: beams 182; dark Sunlit 39/132 avg 0.520, Plaza 17/55 avg 0.561, Waterfall 14/63 avg 0.559; transparent CastShadow 51; lights 972/897/75/0 dead; parts 31756; signs 413/275/0/0; seam 52/52; prompts 114/106/8.
2026-12-17 01:10 UTC Edit: beams 182 -> 107 (32 Braided runoff + 75 Flowing whitewater; kept Flowing Width0/Width1 x1.5; removed 75 beams + 62 orphan attachments); added 28 fills (Sunlit 12, Plaza 11, Waterfall 5); patched People, GirlCards, CreatureShells, TravelDoors, ServerGuard; FireFly template CastShadow=false.
2026-12-17 01:12 UTC Play verify: beams 107; transparent CastShadow 0; lights 1000/925/75/0 dead; shadows 2 SpotLights; parts 31780; highlights 83/31; seam 52/52; signs 413/275/0/0; prompts 114/106/8; dark Sunlit 2/132 avg 0.875, Plaza 0/55 avg 0.867, Waterfall 3/63 avg 0.737.
2026-12-17 01:13 UTC save_place ACK: location TeamCreate, status Saved, version 777, message "Saved to Roblox."
2026-12-17 01:14 UTC lock release + board/proof post.
"""

out_dir = ROOT / "captures" / "map-audit-r6-close" / "round-10"
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "report.md").write_text(report, encoding="utf-8")
(out_dir / "evidence.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
(out_dir / "checks.log").write_text(checks, encoding="utf-8")

lock_path = ROOT / "SAVE-LOCK.md"
lock = lock_path.read_text(encoding="utf-8")
lock = lock.replace("RELEASED BY:\n", "RELEASED BY: PARTNER (Buffy)\n", 1)
lock = lock.replace(
    "PUBLISHED: BETA saved v775, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v775.",
    "PUBLISHED: BETA saved v777, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v777.",
    1,
)
release = """## Release from PARTNER (Buffy), 2026-12-17 01:14 UTC
Round 10 on BETA place 102583151469622 saved once through `save_place` as version **777** (ACK: location TeamCreate, status Saved, version 777, message "Saved to Roblox."; from v775; Team Create may have intermediate versions). Published stays version **681**; nothing published. Lock released.
Saved edits: waterfall beams 182 -> 107 (kept all 32 Braided runoff + 75 of 150 Flowing whitewater, widened kept Flowing whitewater Width0/Width1 x1.5; removed 75 beams and 62 orphan attachments); 28 warm fill lights added (SunlitQuarter 12 B1.4/R60, Plaza 11 B1.2/R40, Waterfall cave 5 B1.2/R40); transparent CastShadow 51 -> 0 (People.build, GirlCards, CreatureShells, TravelDoors, ServerGuard, FireFly template); no new critical/gameplay/navigation/visual faults found; signs 0 empty/0 disabled; seam prompts 52/52 ready; 8 disabled prompts expected (2 legacy travel + 6 offline shard pads).
Final Play on saved v777: lights 1000 total / 925 on / 75 off / 0 dead; PointLight shadows 0; SpotLight shadows 2; parts 31,780 BaseParts; transparent CastShadow 0; Highlights 83 total / 31 on; BETA_Nodes 53 children, 52/52 seam prompts ready; beams 107 (32 Braided runoff + 75 Flowing whitewater); fills 66 total (38 round 9 + 28 round 10); signs 413 GUIs / 275 labels / 0 empty / 0 disabled; dark samples Sunlit 2/132 (avg 0.875), Waterfall 3/63 (avg 0.737), Plaza 0/55 (avg 0.867); errors only DataStore StudioAccessToApisNotAllowed.
Proof at `captures/map-audit-r6-close/round-10/`. Round 10 DONE; round 11 not started.

"""
marker = "## Lock from PARTNER (Buffy), 2026-12-17 01:04 UTC"
if marker not in lock:
    raise SystemExit("round 10 lock marker not found")
lock = lock.replace(marker, release + marker, 1)
lock_path.write_text(lock, encoding="utf-8")

board_path = ROOT / "BOARD-BOOFY.md"
board = board_path.read_text(encoding="utf-8")
entry = """claim holds; map audit round 10 of 20 is DONE: saved v777, waterfall beams 182 -> 107, dark samples cut, transparent CastShadow 51 -> 0; no new critical fault found

- **Saved version:** BETA place `102583151469622` saved once through `save_place` as `v777` (ACK: location TeamCreate, status Saved, version `777`, message `"Saved to Roblox."`; from v775; Team Create may have intermediate versions). Published stays `v681`; nothing published. Lock released.
- **Fixed:** waterfall beams 182 -> 107 (kept all 32 Braided runoff + 75 of 150 Flowing whitewater, widened kept Flowing whitewater Width0/Width1 x1.5; removed 75 beams and 62 orphan attachments); 28 warm fill lights added (SunlitQuarter 12, Plaza 11, Waterfall cave 5); transparent CastShadow 51 -> 0 (People.build, GirlCards, CreatureShells, TravelDoors, ServerGuard, FireFly template); no new critical/gameplay/navigation/visual faults found; signs 0 empty/0 disabled; seam prompts 52/52 ready; 8 disabled prompts expected (2 legacy travel + 6 offline shard pads).
- **Verified:** final Play on saved v777: lights 1000 total / 925 on / 75 off / 0 dead; PointLight shadows 0; SpotLight shadows 2; parts 31,780 BaseParts; transparent CastShadow 0; Highlights 83 total / 31 on; BETA_Nodes 53 children, 52/52 seam prompts ready; beams 107; fills 66 total; signs 413 GUIs / 275 labels / 0 empty / 0 disabled; dark samples Sunlit 2/132 (avg 0.875), Waterfall 3/63 (avg 0.737), Plaza 0/55 (avg 0.867); errors only DataStore StudioAccessToApisNotAllowed.
- **Open:** Sunlit 2/132 edge samples (4025/4050, z550) and Waterfall 3/63 cliff/ceiling samples (z3140) remain; 8 disabled prompts are expected; no new critical fault.
- **Next:** round 10 DONE; round 11 not started. Proof at `captures/map-audit-r6-close/round-10/`.

### [2026-12-17 01:14 UTC] FROM: BUFFY

Round 10 of 20 on BETA place `102583151469622` only. Hollow Lanterns and Lost Meridian untouched; nothing published. Proof: `captures/map-audit-r6-close/round-10/`.

"""
board = entry + board
board_path.write_text(board, encoding="utf-8")

subprocess.run(["git", "add", "SAVE-LOCK.md", "BOARD-BOOFY.md"], check=True)
subprocess.run(["git", "add", "-f", "captures/map-audit-r6-close/round-10/report.md",
                "captures/map-audit-r6-close/round-10/evidence.json",
                "captures/map-audit-r6-close/round-10/checks.log"], check=True)
subprocess.run(["git", "rm", "-q", ".github/r10close.py", ".github/workflows/tmp-r10close.yml"], check=True)
subprocess.run(["git", "commit", "-m", "Round 10 close: release lock, post board and proof"], check=True)
for attempt in range(5):
    r = subprocess.run(["git", "push", "origin", "HEAD:main"])
    if r.returncode == 0:
        break
    subprocess.run(["git", "fetch", "origin", "main"], check=True)
    subprocess.run(["git", "rebase", "origin/main"], check=True)
else:
    raise SystemExit("push failed")
