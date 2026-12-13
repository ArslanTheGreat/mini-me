#!/usr/bin/env python3
"""The finishing window: one command, one pass, no judgement calls.

    python3 tools/finish_repair.py

It runs in under four minutes so it fits in one quiet gap in the place:

1. hash every repo file against the place and print the table. **If any row differs it stops** and names them; it
   touches nothing. That is how the nine scripts that are newer in the place than in the repo stay safe.
2. in Edit: make the air (`RusticLook.LocalAtmosphere`), build the crowns (`RusticShapes.start`), and read back
   `HG_SpotCount`, `HG_TrunkCount`, `HG_CrownCount`, `HG_BareSpotCount` and the bare names.
3. in Play: stand the character at six fixed cameras - the positions are in this file, so the same six pictures can
   be taken again and compared - and take them.
4. lock, snapshot the parts, save, snapshot again, diff, gate. If the diff is not the crowns we just built and
   nothing was removed, moved or resized, it does not print the success line.
5. one summary: version, counts, six paths, the diff line.

It never publishes. It refuses to run while `SAVE-LOCK.md` names another holder.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

def BRIDGE_URL() -> str:
    """The tunnel address with a leading 'h' restored: the stored secret says `ttps://`."""
    url = os.environ["ROBLOX_MCP_BRIDGE_URL"]
    return "h" + url if url.startswith("ttps") else url


ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import deploy  # noqa: E402

WHO = "BUFFY"
PICTURES = ROOT / "captures" / "p161"
LOCK = ROOT / "SAVE-LOCK.md"

# Six fixed shots. `stand` is where the character goes, `camera` is where the lens sits, `look` is what it points at.
# They are world coordinates, so the same six pictures can be taken again later and compared.
SHOTS = [
    {
        "name": "door",
        "what": "a travel door standing as a portal",
        "stand": (4022.0, 3.5, 823.0),
        "camera": (4032.0, 6.0, 828.0),
        "look": (4022.0, 4.5, 816.0),
    },
    {
        "name": "wall",
        "what": "a painted wall in the town",
        "stand": (4050.0, 5.0, 850.0),
        "camera": (4036.0, 8.0, 862.0),
        "look": (4050.0, 4.0, 828.0),
    },
    {
        "name": "sky",
        "what": "the hazy sky over the town",
        "stand": (4050.0, 5.0, 850.0),
        "camera": (4050.0, 16.0, 868.0),
        "look": (4050.0, 70.0, 960.0),
    },
    {
        "name": "card",
        "what": "the floating gem girl card",
        "stand": (3997.0, 4.0, 817.0),
        "camera": (4004.0, 7.0, 824.0),
        "look": (3997.0, 5.2, 817.0),
    },
    {
        "name": "chibi",
        "what": "the chibi on the shoulder",
        "stand": (3997.0, 4.0, 817.0),
        "camera": (4002.4, 6.4, 819.6),
        "look": (3997.4, 4.8, 817.0),
    },
    {
        "name": "crown",
        "what": "one tree with its crown",
        "stand": (3938.8, 4.0, 898.0),
        "camera": (3938.8, 13.0, 908.0),
        "look": (3938.8, 17.0, 883.2),
    },
]

AIR_CODE = """
local server = game:GetService("ServerScriptService"):FindFirstChild("BetaServer", true)
local ok, err = pcall(function()
	local Look = require(server:WaitForChild("RusticLook"))
	Look.LocalAtmosphere()
end)
local Lighting = game:GetService("Lighting")
local air = Lighting:FindFirstChildOfClass("Atmosphere")
local sky = Lighting:FindFirstChildOfClass("Sky")
return string.format("air %s density %.2f haze %.2f | sky %s", tostring(air ~= nil),
	air and air.Density or -1, air and air.Haze or -1, tostring(sky and sky.Name)) .. (ok and "" or (" | error " .. tostring(err)))
"""

CROWN_CODE = """
local server = game:GetService("ServerScriptService"):FindFirstChild("BetaServer", true)
local Shapes = require(server:WaitForChild("RusticShapes"))
local ok, err = pcall(function() Shapes.start() end)
local bare = workspace:GetAttribute("HG_BareSpots")
local line = string.format("spots %s trunks %s crowned %s bare %s",
	tostring(workspace:GetAttribute("HG_SpotCount")),
	tostring(workspace:GetAttribute("HG_TrunkCount")),
	tostring(workspace:GetAttribute("HG_CrownCount")),
	tostring(workspace:GetAttribute("HG_BareSpotCount")))
if bare then line = line .. " | bare names " .. tostring(bare) end
return line .. (ok and "" or (" | error " .. tostring(err)))
"""


class Bridge:
    """Everything that touches the place, in one object, so a test can stand in for it."""

    def __init__(self) -> None:
        self.writes = 0

    def luau(self, code: str, datamodel: str = "Edit") -> str:
        self.writes += 1
        return deploy.luau(code, datamodel)

    def state(self) -> str:
        return deploy.call("get_studio_state", 40)

    def play(self, start: bool) -> str:
        self.writes += 1
        return deploy.call("start_stop_play", 180, is_start=start)

    def capture(self, path: Path) -> list[Path]:
        from playtest.mcp_http_bridge import call as raw_call, save_images, image_bytes

        path.parent.mkdir(parents=True, exist_ok=True)
        result = raw_call(BRIDGE_URL(), os.environ["ROBLOX_MCP_BRIDGE_TOKEN"], 180,
                          "screen_capture", capture_id="P161_" + path.stem, studio_id=deploy.SID)
        raw = image_bytes(result) if isinstance(result, dict) else []
        return save_images(result, path.parent, path.stem) if raw else []

    def snapshot(self, name: str) -> bool:
        subprocess.run([sys.executable, str(ROOT / "tools" / "p142_parts_export.py")], cwd=ROOT,
                       capture_output=True, text=True)
        done = subprocess.run([sys.executable, str(ROOT / "scripts" / "place_snapshot.py"), "take", name],
                              cwd=ROOT, capture_output=True, text=True)
        return done.returncode == 0

    def snapshot_diff(self, before: str, after: str) -> str:
        done = subprocess.run([sys.executable, str(ROOT / "scripts" / "place_snapshot.py"), "diff", before, after],
                              cwd=ROOT, capture_output=True, text=True)
        return (done.stdout + done.stderr).strip()

    def save(self) -> str:
        self.writes += 1
        return deploy.call("save_place", 300)


def lock_holder(root: Path = ROOT) -> str:
    path = root / "SAVE-LOCK.md"
    if not path.is_file():
        return "nobody"
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.upper().startswith("HOLDER:"):
            value = line.split(":", 1)[1].strip().strip("*_` ").lower()
            # "nobody", "free", "-" and an empty line all mean the lock is open
            if value in ("", "-", "nobody", "free", "open"):
                return "nobody"
            return value
    return "nobody"


def take_lock(root: Path = ROOT, holder: str = WHO, note: str = "finish_repair") -> None:
    (root / "SAVE-LOCK.md").write_text(
        "# Who may save BETA right now\n\nOne line only, rewritten by the holder, and only by the holder:\n\n"
        f"HOLDER: {holder}\nSINCE: {time.strftime('%Y-%m-%d %H:%M')}\n"
        f"EXPIRES: {time.strftime('%Y-%m-%d %H:%M', time.localtime(time.time() + 3 * 3600))}\nNOTE: {note}\n",
        encoding="utf-8",
    )


def release_lock(root: Path = ROOT, note: str = "") -> None:
    (root / "SAVE-LOCK.md").write_text(
        "# Who may save BETA right now\n\nOne line only, rewritten by the holder, and only by the holder:\n\n"
        "HOLDER: nobody\nSINCE: -\nEXPIRES: -\n" + f"NOTE: {note}\n",
        encoding="utf-8",
    )


def shot_code(shot: dict) -> str:
    stand = shot["stand"]
    camera = shot["camera"]
    look = shot["look"]
    return f"""
local Players = game:GetService("Players")
local p = Players.LocalPlayer
for _ = 1, 40 do
	if p.Character and p.Character:FindFirstChild("HumanoidRootPart") then break end
	task.wait(0.25)
end
local char = p.Character
local root = char and char:FindFirstChild("HumanoidRootPart")
if not root then return "no character" end
root.CFrame = CFrame.new({stand[0]}, {stand[1]}, {stand[2]}) * CFrame.lookAt(Vector3.new({stand[0]}, {stand[1]}, {stand[2]}), Vector3.new({look[0]}, {stand[1]}, {look[2]}))
local cam = workspace.CurrentCamera
cam.CameraType = Enum.CameraType.Scriptable
cam.FieldOfView = 60
cam.CFrame = CFrame.lookAt(Vector3.new({camera[0]}, {camera[1]}, {camera[2]}), Vector3.new({look[0]}, {look[1]}, {look[2]}))
task.wait(0.35)
return string.format("stood %.1f,%.1f,%.1f | camera %.1f,%.1f,%.1f", root.Position.X, root.Position.Y, root.Position.Z, cam.CFrame.Position.X, cam.CFrame.Position.Y, cam.CFrame.Position.Z)
"""


def counts_from(line: str) -> dict[str, str]:
    out: dict[str, str] = {}
    parts = line.split()
    for key in ("spots", "trunks", "crowned", "bare"):
        if key in parts and parts.index(key) + 1 < len(parts):
            out[key] = parts[parts.index(key) + 1]
    if "bare names" in line:
        out["bare_names"] = line.split("bare names", 1)[1].strip(" |")
    return out


def parse_diff(line: str) -> dict[str, int]:
    import re

    found = {}
    for key in ("added", "removed", "moved", "resized"):
        match = re.search(rf"{key}\D{{0,4}}(\d+)", line)
        if match:
            found[key] = int(match.group(1))
    return found


def compare(root: Path = ROOT) -> list[str]:
    """Every repo file whose hash is not the place's, as readable rows."""
    files = deploy.repo_files()
    sources = deploy.place_sources([place for _path, place in files])
    differing = []
    for path, place_path in files:
        repo = path.read_text(encoding="utf-8").rstrip("\n")
        source = sources.get(place_path)
        if source is None or deploy.sha(source.rstrip("\n")) != deploy.sha(repo):
            differing.append(f"{path.relative_to(root).as_posix()} -> {place_path}")
    return differing


def run(bridge: Bridge | None = None, root: Path = ROOT, pictures: Path = PICTURES,
        compared: list[str] | None = None) -> int:
    bridge = bridge or Bridge()
    holder = lock_holder(root)
    if holder not in ("nobody", WHO):
        print(f"finish: SAVE-LOCK.md names {holder}. Not my window; nothing was touched.")
        return 3

    # 1. the gate
    differing = compared if compared is not None else compare(root)
    total = len(deploy.repo_files()) if compared is None else len(deploy.repo_files())
    print(f"finish: {total} files, {total - len(differing)} same, {len(differing)} different")
    if differing:
        for row in differing:
            print("  different: " + row)
        print("finish: the place is not the repo. Nothing was written and nothing was saved.")
        print("finish: bring these into main first, or leave them to the chat that owns them.")
        return 1

    # 2. the air, then the crowns, then the five counts
    air = bridge.luau(AIR_CODE, "Edit")
    print("finish: " + air.strip())
    crowns = bridge.luau(CROWN_CODE, "Edit")
    print("finish: " + crowns.strip())
    counts = counts_from(crowns)

    # 3. Play, six fixed cameras, six pictures
    state = bridge.state()
    if "Edit" in state:
        bridge.play(True)
        time.sleep(8)
    taken = []
    for shot in SHOTS:
        bridge.luau(shot_code(shot), "Client")
        time.sleep(0.4)
        files_saved = bridge.capture(pictures / f"p161-{shot['name']}.png")
        path = files_saved[0] if files_saved else None
        taken.append((shot["name"], path))
        print(f"finish: {shot['name']} - {shot['what']}: {path}")

    # 4. lock, snapshot, save, snapshot, diff, gate
    take_lock(root, WHO, "finish_repair: air, crowns, six pictures")
    before = bridge.snapshot("before-p161")
    answer = bridge.save()
    after = bridge.snapshot("after-p161")
    diff = bridge.snapshot_diff("before-p161", "after-p161")
    print("finish: save -> " + answer.strip()[:120])
    print("finish: diff -> " + diff.splitlines()[-1][:160] if diff else "finish: diff -> no answer")
    numbers = parse_diff(diff)
    allowed_added = int(counts.get("crowned", "0") or 0) * 8
    clean = numbers.get("removed", 1) == 0 and numbers.get("moved", 1) == 0 \
        and numbers.get("resized", 1) == 0 and numbers.get("added", 10 ** 9) <= allowed_added
    release_lock(root, "finish_repair finished" if clean else "finish_repair saved but the diff did not match")

    # 5. one summary
    version = ""
    for token in answer.split():
        if token.lower().startswith("v") and token[1:].isdigit():
            version = token
    print("\nfinish: summary")
    print(f"  version: {version or answer.strip()[:60]}")
    print(f"  counts: spots {counts.get('spots')} / trunks {counts.get('trunks')} / crowned {counts.get('crowned')} / bare {counts.get('bare')}")
    if counts.get("bare_names"):
        print(f"  bare spots: {counts['bare_names']}")
    for name, path in taken:
        print(f"  picture {name}: {path}")
    print(f"  diff: {diff.splitlines()[-1] if diff else 'none'}")
    if not clean:
        print("  THE DIFF IS NOT WHAT THIS PASS MEANT TO DO. No success line.")
        return 4
    if len([1 for _name, path in taken if path]) != 6:
        print("  fewer than six pictures landed. No success line.")
        return 4
    print(f"  FINISHED: BETA {version or 'saved'}, counts and six pictures above.")
    return 0


def main(argv: list[str]) -> int:
    return run()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
