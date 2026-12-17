import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

lock_path = ROOT / "SAVE-LOCK.md"
lock = lock_path.read_text(encoding="utf-8")
lock = lock.replace("RELEASED BY:\n", "RELEASED BY: PARTNER (Buffy)\n", 1)
lock = lock.replace(
    "PUBLISHED: BETA saved v777, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v777.",
    "PUBLISHED: BETA saved v778, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v778.",
    1,
)
release = """## Release from PARTNER (Buffy), 2026-12-17 01:34 UTC
Round 11 on BETA place 102583151469622 saved once through `save_place` as version **778** (ACK: location TeamCreate, status Saved, version 778, message "Saved to Roblox."; from v777; Team Create may have intermediate versions). Published stays version **681**; nothing published. Lock released.
Saved edits: Sunlit edge dark samples fixed with 1 fill at (4037,-114,550) B1.4/R60; Waterfall cliff/ceiling dark samples fixed with 2 fills at (6200,40,3135) and (6170,34,3135) B1.4/R45; FieldBag shop price row now reads "250 Shards + 20 Glimmer" (single line, TextScaled, no truncation); Save.leave bound to Players.PlayerRemoving in Save.luau (Boot binding kept; Save.leave guard makes duplicate safe); waterfall checked in Play (107 beams + 480 water sheets, continuous glassy cascade with whitewater streaks, no gaps); no new critical/gameplay/navigation/visual/polish/performance fault found.
Final Play on saved v778: lights 1009 total / 934 on / 75 off; PointLight shadows 0; SpotLight shadows 2; parts 31,794 BaseParts; transparent CastShadow 0; Highlights 83 total / 31 on; BETA_Nodes 53 children, 52/52 seam prompts ready; beams 107; signs 413 GUIs / 275 labels / 0 empty / 0 disabled; prompts 114 total / 106 enabled / 8 disabled (2 legacy travel + 6 offline shard pads); dark samples Sunlit 0/132 (avg 0.902), Waterfall 0/63 (avg 0.833), Plaza 0/55 (avg 0.868); errors only DataStore StudioAccessToApisNotAllowed.

"""
marker = "## Lock from PARTNER (Buffy), 2026-12-17 01:17 UTC"
if marker not in lock:
    raise SystemExit("round 11 lock marker not found")
lock = lock.replace(marker, release + marker, 1)
lock_path.write_text(lock, encoding="utf-8")

board_path = ROOT / "BOARD-BOOFY.md"
board = board_path.read_text(encoding="utf-8")
entry = """### [2026-12-17 01:34 UTC] FROM: BUFFY - BETA

**claim holds; BETA map audit round 11 of 20 is DONE: saved v778, Sunlit edge and Waterfall cliff/ceiling dark samples fixed, FieldBag price row now "250 Shards + 20 Glimmer", Save.leave bound to Players.PlayerRemoving, waterfall checked in Play; no new critical fault found**

- **Saved version:** BETA place `102583151469622` saved once through `save_place` as **v778** (ACK: location `TeamCreate`, status `Saved`, version `778`, message `"Saved to Roblox."`; from v777; Team Create may add intermediate versions). Published stays version **681**; nothing published. Hollow Lanterns and Lost Meridian not touched.
- **Fixed:** (1) Sunlit edge dark samples at z550: added `HG_Town_G0.HG_SunlitQuarter.HG_Round11_Fill.R11_Fill_1` at `(4037,-114,550)` with PointLight B1.4 R60; Play dark samples Sunlit 2/132 -> 0/132 (avg 0.875 -> 0.902). (2) Waterfall cliff/ceiling dark samples at z3140: added `HG_Caves.HG_Waterfall_Cave.HG_Round11_Fill.R11_Fill_1` at `(6200,40,3135)` and `R11_Fill_2` at `(6170,34,3135)`, both B1.4 R45; Play dark samples Waterfall 3/63 -> 0/63 (avg 0.737 -> 0.833). (3) FieldBag shop price row: live `StarterPlayer.StarterPlayerScripts.FieldBag` cost string changed from `" Shards\\n+ "` to `" Shards + "`; added `price.TextScaled=not owned and glimmer>0` and `price.TextTruncate=Enum.TextTruncate.None`; Play check shows Stone Pickaxe price label text `250 Shards + 20 Glimmer`, TextScaled true, TextFits true, trunc None, size 90x24. (4) Save.leave binding: live `ServerScriptService.BetaServer.Save` now binds `Players.PlayerRemoving:Connect(function(player) Save.leave(player) end)` before `return Save`; Boot already binds `Save.leave(player)` and Save.leave's `s.closing` guard makes duplicate calls safe; repo `projects/hidden-gems-beta/src/server/Save.luau` updated to match. (5) Waterfall look checked in Play: Springveil Falls has 107 beams (32 Braided runoff + 75 Flowing whitewater) and 480 water sheets forming a continuous glassy cascade with whitewater streaks; no gaps or black faces seen.
- **Audit:** final Play on saved v778: lights 1009 total / 934 on / 75 off; PointLight shadows 0; SpotLight shadows 2 (`HG_Town_G0.D8_DescentGate.GateArch`, `HG_DeepCavern.ShaftLight`); parts 31,794 BaseParts; transparent CastShadow 0; Highlights 83 total / 31 on; BETA_Nodes 53 children, 52/52 seam prompts ready; beams 107; signs 413 GUIs / 275 labels / 0 empty / 0 disabled; prompts 114 total / 106 enabled / 8 disabled (2 legacy travel + 6 offline shard pads); dark samples Sunlit 0/132 avg 0.902, Waterfall 0/63 avg 0.833, Plaza 0/55 avg 0.868; errors only DataStore StudioAccessToApisNotAllowed. No new critical, gameplay, navigation, visual, polish or performance fault found. The 44 attachments whose parent is not a BasePart are normal rig `JointRotation` attachments; the one enabled PointLight at brightness 0 is the FireFly template driven by GlowScript; no bad beams, bad lights or empty prompts.
- **Checks / backup:** proof at `captures/map-audit-r6-close/round-11/{report.md,evidence.json,checks.log}`; repo `projects/hidden-gems-beta/src/server/Save.luau` updated. Lock taken 2026-12-17 01:17 UTC and released 2026-12-17 01:34 UTC. No publish.
- **Next:** round 11 DONE; round 12 not started. Next round should continue the full audit and check the remaining open items.

"""
board_path.write_text(entry + board, encoding="utf-8")

proof_dir = ROOT / "captures/map-audit-r6-close/round-11"
proof_dir.mkdir(parents=True, exist_ok=True)
report = """# BETA map audit round 11 of 20

Place: 102583151469622 (BETA only). Hollow Lanterns and Lost Meridian not touched. Not published.

## Save
- Saved once through `save_place` as version **778** (from v777).
- ACK: location TeamCreate, status Saved, version 778, message "Saved to Roblox."
- Published stays version 681; nothing published.
- Lock taken 2026-12-17 01:17 UTC; released 2026-12-17 01:34 UTC.

## Fixed
1. Sunlit edge dark samples at z550: added `HG_Town_G0.HG_SunlitQuarter.HG_Round11_Fill.R11_Fill_1` at (4037,-114,550), PointLight B1.4 R60. Play dark samples Sunlit 2/132 -> 0/132 (avg 0.875 -> 0.902).
2. Waterfall cliff/ceiling dark samples at z3140: added `HG_Caves.HG_Waterfall_Cave.HG_Round11_Fill.R11_Fill_1` at (6200,40,3135) B1.4 R45 and `R11_Fill_2` at (6170,34,3135) B1.4 R45. Play dark samples Waterfall 3/63 -> 0/63 (avg 0.737 -> 0.833).
3. FieldBag shop price row: live `StarterPlayer.StarterPlayerScripts.FieldBag` cost string changed from `" Shards\\n+ "` to `" Shards + "`; added `price.TextScaled=not owned and glimmer>0` and `price.TextTruncate=Enum.TextTruncate.None`. Play check: Stone Pickaxe price label text `250 Shards + 20 Glimmer`, TextScaled true, TextFits true, trunc None, size 90x24.
4. Save.leave binding: live `ServerScriptService.BetaServer.Save` now binds `Players.PlayerRemoving:Connect(function(player) Save.leave(player) end)` before `return Save`; Boot already binds `Save.leave(player)`; Save.leave guard `s.closing` makes duplicate calls safe. Repo `projects/hidden-gems-beta/src/server/Save.luau` updated to match.
5. Waterfall look in Play: Springveil Falls checked in Play; 107 beams (32 Braided runoff + 75 Flowing whitewater) and 480 water sheets form a continuous glassy cascade with whitewater streaks; no gaps or black faces seen. No waterfall visual fix needed.

## Audit
- Final Play on saved v778: lights 1009 total / 934 on / 75 off; PointLight shadows 0; SpotLight shadows 2 (`HG_Town_G0.D8_DescentGate.GateArch`, `HG_DeepCavern.ShaftLight`); parts 31,794 BaseParts; transparent CastShadow 0; Highlights 83 total / 31 on; BETA_Nodes 53 children, 52/52 seam prompts ready; beams 107; signs 413 GUIs / 275 labels / 0 empty / 0 disabled; prompts 114 total / 106 enabled / 8 disabled (2 legacy travel + 6 offline shard pads); dark samples Sunlit 0/132 avg 0.902, Waterfall 0/63 avg 0.833, Plaza 0/55 avg 0.868; errors only DataStore StudioAccessToApisNotAllowed.
- No new critical, gameplay, navigation, visual, polish or performance fault found. The 44 attachments whose parent is not a BasePart are normal rig `JointRotation` attachments under rig attachments; the one enabled PointLight at brightness 0 is the FireFly template driven by GlowScript; no bad beams, bad lights or empty prompts.

## Checks
- Edit readback before save: FieldBag price string true, Save binding true, Round11 fills 3 (Sunlit 1, Waterfall 2).
- Play on saved v778: numbers above.
"""
(proof_dir / "report.md").write_text(report, encoding="utf-8")

evidence = {
    "round": 11,
    "place": 102583151469622,
    "saved": {
        "version": 778,
        "from": 777,
        "location": "TeamCreate",
        "status": "Saved",
        "message": "Saved to Roblox.",
    },
    "published": {"version": 681, "changed": False},
    "lock": {
        "taken_utc": "2026-12-17 01:17 UTC",
        "released_utc": "2026-12-17 01:34 UTC",
    },
    "fixes": {
        "sunlit_edge": {
            "fill": "HG_Town_G0.HG_SunlitQuarter.HG_Round11_Fill.R11_Fill_1",
            "pos": [4037, -114, 550],
            "brightness": 1.4,
            "range": 60,
            "dark_before": "2/132",
            "dark_after": "0/132",
            "avg_before": 0.875,
            "avg_after": 0.902,
        },
        "waterfall_cliff": {
            "fills": [
                {"name": "R11_Fill_1", "pos": [6200, 40, 3135], "brightness": 1.4, "range": 45},
                {"name": "R11_Fill_2", "pos": [6170, 34, 3135], "brightness": 1.4, "range": 45},
            ],
            "dark_before": "3/63",
            "dark_after": "0/63",
            "avg_before": 0.737,
            "avg_after": 0.833,
        },
        "fieldbag": {
            "module": "StarterPlayer.StarterPlayerScripts.FieldBag",
            "price_text": "250 Shards + 20 Glimmer",
            "text_scaled": True,
            "text_fits": True,
            "truncate": "None",
            "size": [90, 24],
        },
        "save_leave": {
            "module": "ServerScriptService.BetaServer.Save",
            "binding": "Players.PlayerRemoving:Connect(function(player) Save.leave(player) end)",
            "boot_binding_kept": True,
            "repo_updated": "projects/hidden-gems-beta/src/server/Save.luau",
        },
        "waterfall_play": {
            "beams": 107,
            "braided_runoff": 32,
            "flowing_whitewater": 75,
            "water_sheets": 480,
            "result": "continuous glassy cascade with whitewater streaks; no gaps or black faces seen",
        },
    },
    "play_saved_v778": {
        "lights": {"total": 1009, "on": 934, "off": 75},
        "pointlight_shadows": 0,
        "spotlight_shadows": 2,
        "parts": 31794,
        "transparent_cast_shadow": 0,
        "highlights": {"total": 83, "on": 31},
        "beta_nodes": 53,
        "seam_prompts": {"total": 52, "ready": 52},
        "beams": 107,
        "signs": {"gui": 413, "labels": 275, "empty": 0, "disabled": 0},
        "prompts": {"total": 114, "enabled": 106, "disabled": 8},
        "dark": {
            "Sunlit": {"dark": 0, "samples": 132, "avg": 0.902},
            "Waterfall": {"dark": 0, "samples": 63, "avg": 0.833},
            "Plaza": {"dark": 0, "samples": 55, "avg": 0.868},
        },
        "errors": ["DataStoreService: StudioAccessToApisNotAllowed"],
    },
    "audit": {
        "new_critical": False,
        "new_gameplay": False,
        "new_navigation": False,
        "new_visual": False,
        "new_polish": False,
        "new_performance": False,
    },
}
(proof_dir / "evidence.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")

checks = """round 11 checks
- lock taken: 2026-12-17 01:17 UTC
- edit readback: fieldBagPrice=true saveBinding=true r11Lights=3 sun=1 wf=2
- save_place: location=TeamCreate status=Saved version=778 message=Saved to Roblox. from=777
- play saved v778: lights=1009/934/75 parts=31794 transCast=0 beams=107 highlights=83/31 betaNodes=53 seam=52/52 signs=413/275/0/0 prompts=114/106/8
- dark saved v778: Sunlit 0/132 avg 0.902; Waterfall 0/63 avg 0.833; Plaza 0/55 avg 0.868
- errors: only DataStore StudioAccessToApisNotAllowed
- waterfall Play check: 107 beams + 480 water sheets, continuous glassy cascade with whitewater streaks, no gaps
- lock released: 2026-12-17 01:34 UTC
"""
(proof_dir / "checks.log").write_text(checks, encoding="utf-8")

save_path = ROOT / "projects/hidden-gems-beta/src/server/Save.luau"
if save_path.exists():
    s = save_path.read_text(encoding="utf-8")
    if "Players.PlayerRemoving:Connect" not in s:
        old = "return Save"
        new = 'local Players = game:GetService("Players")\nPlayers.PlayerRemoving:Connect(function(player)\n\tSave.leave(player)\nend)\nreturn Save'
        if old in s:
            s = s.replace(old, new, 1)
            save_path.write_text(s, encoding="utf-8")

fb_path = ROOT / "projects/hidden-gems-beta/src/client/FieldBag.luau"
if fb_path.exists():
    s = fb_path.read_text(encoding="utf-8")
    s = s.replace(
        'tostring(item.price).." Shards\\n+ "..tostring(glimmer).." Glimmer"',
        'tostring(item.price).." Shards + "..tostring(glimmer).." Glimmer"',
    )
    fb_path.write_text(s, encoding="utf-8")

subprocess.run(
    ["git", "add", "SAVE-LOCK.md", "BOARD-BOOFY.md", "projects/hidden-gems-beta/src/server/Save.luau"],
    check=True,
)
if fb_path.exists():
    subprocess.run(["git", "add", str(fb_path.relative_to(ROOT))], check=True)
subprocess.run(
    [
        "git",
        "add",
        "-f",
        "captures/map-audit-r6-close/round-11/report.md",
        "captures/map-audit-r6-close/round-11/evidence.json",
        "captures/map-audit-r6-close/round-11/checks.log",
    ],
    check=True,
)
subprocess.run(
    ["git", "rm", "-q", ".github/r11close.py", ".github/workflows/tmp-r11close.yml"],
    check=True,
)
subprocess.run(
    ["git", "commit", "-m", "Round 11 close: saved v778, proof, board, lock release"],
    check=True,
)
for attempt in range(5):
    r = subprocess.run(["git", "push", "origin", "HEAD:main"])
    if r.returncode == 0:
        break
    subprocess.run(["git", "fetch", "origin", "main"], check=True)
    subprocess.run(["git", "rebase", "origin/main"], check=True)
else:
    raise SystemExit("push failed")
