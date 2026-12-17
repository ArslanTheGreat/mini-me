import json
import re
from pathlib import Path

now = "2026-12-17 00:45 UTC"
root = Path(".")

# 1. Release the lock in SAVE-LOCK.md
lock_path = root / "SAVE-LOCK.md"
text = lock_path.read_text(encoding="utf-8")
text = re.sub(r"^HOLDER:.*$", "HOLDER: none", text, count=1, flags=re.M)
text = re.sub(r"^SINCE:.*$", "SINCE:", text, count=1, flags=re.M)
text = re.sub(r"^RELEASED BY:.*$", "RELEASED BY: PARTNER (Buffy)", text, count=1, flags=re.M)
text = re.sub(r"^EXPIRES:.*$", "EXPIRES:", text, count=1, flags=re.M)
text = re.sub(r"^PUBLISHED:.*$", "PUBLISHED: BETA saved v772, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v772.", text, count=1, flags=re.M)
release = f"""

## Release from PARTNER (Buffy), {now}
Round 8 on BETA place 102583151469622 saved once through `save_place` as version **772** (ACK: location TeamCreate, status Saved, version 772, message "Saved to Roblox."; from v770; Team Create may have intermediate versions). Published stays version **681**; nothing published. Lock released.
Saved edits: 16 deep Lamplit glass windows lit B0.9/R12 warm (255,205,140), Shadows false; 5 deep Lamp foot now 1.1-2.0 studs from Amber glass B1.8/R30 and Lampwright sign 9.7 studs from a Lamplit glass light; SunlitQuarter 20 lights on 20 (was 8 for 1,624 parts); VaultDress source skips 10 west pack stones + 3 west props + 3 caps outside pocket z 1128..1152 (source 10013 chars); Clutter climbPlan uses clusterGround (source 20452 chars); Gloaming CampTable y -991.70 gap 0.00, DeepBrazier x4 y -990.70 gap 0.00, Pot y -991.16 gap 0.00, DeepFlame x4 B1.5/R28 size 2.2x3.6x2.2 tr 0.30 y -987.70; market barrels y 3.83 gap 0.00 and crate y 3.81 gap 0.00 (hoops/slat attached); 25 StallGoods balls resized 0.75x0.7x0.75 and seated on StallCounter tops (25 goods boxes checked, 0 bad); Sleeper at (0,-1000000,0) removed; HG_DeepCavern.ShaftLight B1.80/R60; Chest_Cyclotron Handle B0.60/R12; 2 static unanchored reward lights anchored (Chest_Firefly FireFly, StarterCabin Chest_Lantern Glass), 7 remaining unanchored lights are welded creature Crest parts on moving critters (left unanchored by design).
Play audit: boot ends `party ready`; BETA_Nodes 53 children (StarterRock + 52 seams), 52/52 seam prompts ready; 939 lights total, 864 on, 0 enabled dead; deep fixtures 28 total, 28 within 30 studs, 26 within 12, 0 bad; HG_VaultDress outside pocket 0, 4 Ore sacks max gap 0.000003; RusticFinish 25 checked 0 bad; Clutter 137 parts, climb area 36 parts max gap 2.48 (Pulley arm on seated cluster); far parts 0; enabled prompts 94. No repo test suite run; checks are live Studio Edit and Play probes.
Round 8 DONE; round 9 not started. Proof at captures/map-audit-r6-close/round-08/.
"""
if "## Release from PARTNER (Buffy), 2026-12-17 00:45 UTC" not in text:
    text = text.rstrip() + release
lock_path.write_text(text, encoding="utf-8")

# 2. Write round 8 proof files
out_dir = root / "captures" / "map-audit-r6-close" / "round-08"
out_dir.mkdir(parents=True, exist_ok=True)

report = """# Map audit round 8 of 20 - round 7 and round 6 open items fixed

Date: 2026-12-17 00:45 UTC. BETA place 102583151469622. Lock holder PARTNER (Buffy) (taken 2026-12-17 00:39 UTC, released after save).
Saved once through `save_place` as **v772** (ACK: location TeamCreate, status Saved, version 772, message "Saved to Roblox."; from v770; Team Create may have intermediate versions). Published stays **681**; nothing published.

## 1. Fixed items (live Edit + Play numbers)
- 16 deep `Lamplit glass` windows: added `R8_WindowLight` PointLight B0.9/R12 warm (255,205,140), Shadows false. Play: 16/16 deep Lamplit glass have own light; deep fixtures 28 total (Lamplit glass 16, Lamp foot 6, Amber glass 6), 28 within 30 studs, 26 within 12, 0 bad. SunlitQuarter lights 20 total / 20 on (round 6: 8 lights for 1,624 parts).
- 3 Lamp foot + Lampwright sign: 5 deep Lamp foot are 1.1-2.0 studs from Amber glass B1.8/R30; 6th is 12.4 studs from Guide lamp B1.25/R18; Lampwright sign is 9.7 studs from a Lamplit glass B0.9/R12 light.
- Hidden west-wall VaultDress stones: `VaultDress` source skips west pack stones outside pocket z 1128..1152 (10 stones) and west props/caps outside (3 props + 3 caps); source 10013 chars. Play: 0 Pack stone/Vault prop/Prop cap outside pocket; 4 Ore sacks max gap 0.000003.
- HG_Clutter climb clusters: `climbPlan` now uses `clusterGround` (source 20452 chars). Play: 137 parts total; climb area 36 parts, max gap 2.48 (Pulley arm on a seated cluster), bases seated.
- Gloaming camp: CampTable y -991.70 gap 0.00; DeepBrazier x4 y -990.70 gap 0.00; Pot y -991.16 gap 0.00; DeepFlame x4 B1.5/R28, size 2.2x3.6x2.2, transparency 0.30, y -987.70 (bottom -989.50 on brazier top -989.40).
- HG_Town_Dressing market cluster: barrels y 3.83 gap 0.00, crate y 3.81 gap 0.00; hoops y 2.73/4.93 and crate slat y 4.29 follow barrels/crate (attached, not floating).
- RusticFinish stall goods: 25 StallGoods balls resized to 0.75x0.7x0.75 and placed on each StallCounter top (3.86/15.86) in 5 rows; Play 25 goods boxes checked, 0 bad (bottom = counter top, no overhang).
- HG_Gloaming_Reach.Sleeper at (0,-1000000,0): removed; Play sleeperFar 0.
- HG_DeepCavern.ShaftLight: SpotLight B4.00/R120 -> B1.80/R60; Play B1.80/R60.
- Unanchored lights: 2 static reward lights anchored (Chest_Firefly FireFly, StarterCabin Chest_Lantern Glass); Edit unanchored light parts 0. Play 7 remaining are welded creature Crest parts on moving critters (RockBeetle, GlowMoth x3, CrystalCrab, CaveBat x2), all welded=true; left unanchored by design.
- Chest_Cyclotron Handle light B0/R0 -> B0.60/R12; Play B0.60/R12.

## 2. Audit
- Boot: `BETA_BootLog` ends `party ready`; `BETA_Nodes` 53 children (StarterRock + 52 seams), 52/52 seam prompts ready.
- Lights: 939 total, 864 on, 0 enabled with B<=0 or R<=0.
- Far parts: 0; enabled prompts: 94.
- No repo test suite run; checks are live Studio Edit and Play probes.

## 3. Open / round 9 candidates
- No new critical, gameplay, visual or performance fault found in this pass.
- Round 8 DONE; round 9 not started.
"""
(out_dir / "report.md").write_text(report, encoding="utf-8")

evidence = {
    "round": 8,
    "place_id": 102583151469622,
    "date_utc": now,
    "saved_version": 772,
    "save_ack": {"location": "TeamCreate", "status": "Saved", "version": 772, "message": "Saved to Roblox."},
    "before_saved_version": 770,
    "published_version": 681,
    "published": False,
    "lock": {"holder": "PARTNER (Buffy)", "taken_utc": "2026-12-17 00:39 UTC", "released_utc": now, "released_to": "none"},
    "boot_log": "start > requires > save > mining > inventory > loaded > started > players ready > done > village cavern > cavern ready > old seams cleared > tools > tools ready > tool use ready > shop > shop ready > rides > rides ready > cards > cards ready > guidebook > guidebook ready > party > party ready",
    "module_sizes": {"VaultDress": 10013, "Clutter": 20452, "RusticFinish": 10164, "RusticShapes": 16151},
    "fixes": {
        "deep_lamplit_glass_lit": 16,
        "deep_lamplit_glass_total": 16,
        "sunlit_quarter_lights": {"total": 20, "on": 20},
        "lampwright_sign_nearest_light": {"studs": 9.7, "source": "Lamplit glass B0.9/R12"},
        "lamp_foot_deep": {"near_amber_glass_1_1_to_2_0": 5, "near_guide_lamp_12_4": 1},
        "vaultdress_outside_pocket": 0,
        "vaultdress_ore_sacks": {"count": 4, "max_gap": 0.000003},
        "clutter": {"total_parts": 137, "climb_parts": 36, "climb_max_gap": 2.48, "climb_worst": "Pulley arm on seated cluster"},
        "gloaming": {"CampTable_gap": 0.0, "DeepBrazier_gap": 0.0, "Pot_gap": 0.0, "DeepFlame": {"brightness": 1.5, "range": 28, "size": [2.2, 3.6, 2.2], "transparency": 0.3, "y": -987.7}},
        "market_cluster": {"barrel_gap": 0.0, "crate_gap": 0.0, "hoops_and_slat": "attached"},
        "rustic_finish_goods": {"checked": 25, "bad": 0},
        "sleeper_far": 0,
        "shaft_light": {"brightness": 1.8, "range": 60},
        "unanchored_lights": {"static_anchored": 2, "remaining_welded_creature_crests": 7},
        "cyclotron_handle": {"brightness": 0.6, "range": 12}
    },
    "audit": {
        "lights_total": 939,
        "lights_on": 864,
        "enabled_dead_lights": 0,
        "deep_fixtures_total": 28,
        "deep_fixtures_within_30": 28,
        "deep_fixtures_within_12": 26,
        "deep_fixtures_bad": 0,
        "beta_nodes_children": 53,
        "seam_prompts_ready": 52,
        "far_parts": 0,
        "enabled_prompts": 94
    },
    "open": [],
    "round8_done": True,
    "round9_started": False
}
(out_dir / "evidence.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")

checks = """Round 8 checks (BETA place 102583151469622, Studio Edit + Play Server)
- Save: save_place ACK location=TeamCreate status=Saved version=772 message="Saved to Roblox."
- Play boot: ServerStorage.BETA_BootLog ends "party ready"; BETA_Nodes 53 children (StarterRock + 52 seams), 52/52 seam prompts ready.
- Lights: 939 total, 864 on, 0 enabled with B<=0 or R<=0.
- Deep fixtures: 28 total (Lamplit glass 16, Lamp foot 6, Amber glass 6), 28 within 30 studs, 26 within 12, 0 bad.
- SunlitQuarter: 20 lights total, 20 on.
- Lampwright sign: nearest enabled light 9.7 studs (Lamplit glass B0.9/R12).
- Lamp foot: 5 deep near Amber glass B1.8/R30 at 1.1-2.0 studs; 1 at 12.4 near Guide lamp B1.25/R18.
- Sleeper far: 0.
- Gloaming camp: CampTable gap 0.00, DeepBrazier x4 gap 0.00, Pot gap 0.00; DeepFlame x4 B1.5/R28 size 2.2x3.6x2.2 tr 0.30.
- Market cluster: barrels gap 0.00, crate gap 0.00; hoops/slat attached.
- RusticFinish goods: 25 checked, 0 bad.
- VaultDress: outside pocket 0; Ore sacks 4 max gap 0.000003.
- Clutter: 137 parts; climb area 36 parts max gap 2.48 (Pulley arm on seated cluster).
- ShaftLight: B1.80/R60.
- Cyclotron Handle: B0.60/R12.
- Unanchored light parts: Edit 0; Play 7 welded creature Crest parts (moving critters), left unanchored by design.
- Far parts: 0; enabled prompts: 94.
- No repo test suite run; checks are live Studio Edit and Play probes.
"""
(out_dir / "checks.log").write_text(checks, encoding="utf-8")

# 3. Prepend round 8 entry to BOARD-BOOFY.md after our side header
board_path = root / "BOARD-BOOFY.md"
board = board_path.read_text(encoding="utf-8")
entry = f"""### [{now}] FROM: BUFFY

**claim holds; map audit round 8 of 20 is DONE: saved v772, round 7 and round 6 open items fixed; no new critical fault found**

- **Saved version:** BETA place `102583151469622` saved once through `save_place` as `v772` (ACK: location TeamCreate, status Saved, version `772`, message `"Saved to Roblox."`; from v770; Team Create may have intermediate versions). Published stays `v681`; never published. Lock taken 2026-12-17 00:39 UTC and released as `none` after the save.
- **Fixed / proved:** 16 deep Lamplit glass windows lit B0.9/R12 warm; SunlitQuarter 20/20 lights on; Lampwright sign 9.7 studs from light; 5 deep Lamp foot 1.1-2.0 studs from Amber glass B1.8/R30; VaultDress west hidden stones/props 0 outside pocket and 4 Ore sacks gap 0.000003; Clutter climb clusters seated (137 parts, climb max gap 2.48 on Pulley arm); Gloaming CampTable/DeepBrazier x4/Pot gap 0.00 and DeepFlame x4 B1.5/R28 size 2.2x3.6x2.2 tr 0.30; market barrels/crate gap 0.00; RusticFinish 25 goods boxes 0 bad; Sleeper at (0,-1000000,0) gone; ShaftLight B1.80/R60; Cyclotron Handle B0.60/R12; 2 static unanchored reward lights anchored, 7 remaining are welded moving-creature crests.
- **Audit:** boot ends `party ready`; BETA_Nodes 53 children (StarterRock + 52 seams), 52/52 seam prompts ready; 939 lights total, 864 on, 0 enabled dead; deep fixtures 28 total, 28 within 30 studs, 26 within 12, 0 bad; far parts 0; enabled prompts 94. No repo test suite run; checks are live Studio Edit and Play probes.
- **Open:** none new from this pass.
- **Next:** round 8 DONE; round 9 not started. Proof at `captures/map-audit-r6-close/round-08/`.

"""
marker = "# BOARD-BOOFY - our side only\n\n"
if marker in board:
    board = board.replace(marker, marker + entry, 1)
else:
    board = entry + board
board_path.write_text(board, encoding="utf-8")
print("round 8 close files written")
