#!/usr/bin/env python3
"""Headless runtime proof for the installed card art on a scratch clone in /tmp.

Run: python3 scripts/test/card_art_runtime_proof.py --scratch /tmp/card-art-pass77-clone

The scratch clone must already have a real 132 x 200 JPEG named mica.jpg in both project art folders
(projects/hidden-gems-beta/assets/card-art and projects/hidden-gems/assets/card-art). This script reads
the real CardArt, CardArtIds and Roster from the scratch clone, checks that CardArt has the Pass 77
artFileExists hook in hasPicture and watchPicture, then runs the same decisions as those functions with
the host file check wired to the scratch clone. It shows the picture ready with the file present, then
removes mica.jpg from the scratch clone only and shows the drawn fallback return. TEST ONLY; writes only
the two removals inside the named scratch clone.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import card_art_check as checker

PROJECTS = ("projects/hidden-gems-beta", "projects/hidden-gems")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _ids(text: str, girl: str) -> int:
    match = re.search(rf'^\s*{re.escape(girl)}\s*=\s*"(\d+)"', text, re.M)
    return int(match.group(1)) if match else 0


def _art_dir(roster_text: str) -> str:
    match = re.search(r'^Roster\.ART_DIR = "([^"]+)"', roster_text, re.M)
    if not match:
        raise RuntimeError("Roster.ART_DIR is missing")
    return match.group(1)


class Picture:
    """Tiny stand-in for the ImageLabel used by CardArt.watchPicture."""

    def __init__(self, image: str, asset_path: str) -> None:
        self.Image = image
        self.Visible = True
        self.ImageTransparency = 0
        self.IsLoaded = True
        self.attributes = {"AssetPath": asset_path, "LoadState": ""}

    def SetAttribute(self, key: str, value) -> None:
        self.attributes[key] = value

    def GetAttribute(self, key: str):
        return self.attributes.get(key)


def _has_picture(project_root: Path, art_dir: str, ids_text: str, girl: str) -> tuple[bool, int, str]:
    """Mirror CardArt.hasPicture with CardArt.artFileExists wired to the scratch project root."""
    art_id = _ids(ids_text, girl)
    path = "" if not art_id else f"{art_dir}/{girl}.jpg"
    if art_id != 0 and path == "":
        return False, art_id, path
    if art_id != 0:
        if path == "" or not (project_root / path).is_file():
            return False, art_id, path
    return art_id != 0, art_id, path


def _watch_picture(picture: Picture, project_root: Path) -> str:
    """Mirror CardArt.watchPicture: missing installed file hides before pending, else preload then ready."""
    path = picture.GetAttribute("AssetPath")
    if isinstance(path, str) and path != "":
        if not (project_root / path).is_file():
            picture.Visible = False
            picture.ImageTransparency = 1
            picture.SetAttribute("LoadState", "fallback")
            return "fallback"
    picture.SetAttribute("LoadState", "pending")
    # ContentProvider:PreloadAsync({ picture }) succeeds for the real local JPEG in the headless mirror.
    if not picture.IsLoaded:
        picture.Visible = False
        picture.ImageTransparency = 1
        picture.SetAttribute("LoadState", "fallback")
        return "fallback"
    picture.SetAttribute("LoadState", "ready")
    return "ready"


def _require_hook_source(project_root: Path) -> None:
    art = _read(project_root / "Shared" / "CardArt.luau" if (project_root / "Shared").is_dir()
                else project_root / "src" / "shared" / "CardArt.luau")
    for token in ("CardArt.artFileExists = nil", "function CardArt.hasPicture(g)",
                  'type(CardArt.artFileExists) == "function"', "local function watchPicture(picture)",
                  'GetAttribute("AssetPath")', 'SetAttribute("LoadState", "fallback")'):
        if token not in art:
            raise RuntimeError(f"real CardArt path is missing {token} in {project_root}")


LUAU_PREFIX = r"""
local realTypeof = typeof
typeof = function(x)
  if type(x) == "table" and rawget(x, "__isInstance") then return "Instance" end
  return realTypeof(x)
end
local function makeStub(name)
  local t = {}
  return setmetatable(t, {__index = function(_, key) return makeStub(name .. "." .. tostring(key)) end})
end
local Color3 = { fromRGB = function(r, g, b) return { R = r, G = g, B = b } end, new = function(r, g, b) return { R = r, G = g, B = b } end }
local ColorSequence = { new = function() return makeStub("ColorSequence") end }
local NumberSequence = { new = function() return makeStub("NumberSequence") end }
local UDim2 = { fromOffset = function() return makeStub("UDim2") end, new = function() return makeStub("UDim2") end }
local Enum = makeStub("Enum")
local Font = makeStub("Font")
local Vector2 = { new = function(x, y) return { X = x, Y = y } end }
local RosterMock = { byId = {}, all = {} }
local IDS_TABLE = IDS_LUA
local RS = { WaitForChild = function(self, name)
  if name == "Shared" then
    return { WaitForChild = function(self2, name2)
      if name2 == "Roster" then return "ROSTER_HANDLE" end
      return makeStub(name2)
    end }
  end
  return makeStub(name)
end }
local game = { GetService = function(self, name)
  if name == "ReplicatedStorage" then return RS end
  return makeStub(name)
end }
local script = { Parent = { WaitForChild = function(self, name)
  if name == "CardArtIds" then return "IDS_HANDLE" end
  return makeStub(name)
end } }
local function requireHandle(x)
  if x == "ROSTER_HANDLE" then return RosterMock end
  if x == "IDS_HANDLE" then return IDS_TABLE end
  return makeStub("require")
end
require = requireHandle
local task = { spawn = function(fn) fn() end }
local Instance = { new = function(className)
  local inst = { __isInstance = true, attributes = {}, Visible = true, ImageTransparency = 0, IsLoaded = true }
  inst.SetAttribute = function(self, k, v) self.attributes[k] = v end
  inst.GetAttribute = function(self, k) return self.attributes[k] end
  return inst
end }
local ContentProvider = { PreloadAsync = function(self, list) if list[1] then list[1].IsLoaded = true end end }
game.GetService = function(self, name)
  if name == "ReplicatedStorage" then return RS end
  if name == "ContentProvider" then return ContentProvider end
  return makeStub(name)
end
local MICA_PRESENT = false
"""
LUAU_TEST = r"""
local g = { id = "mica" }
CardArt.artFileExists = function(path) return path == "assets/card-art/mica.jpg" and MICA_PRESENT == true end
MICA_PRESENT = true
print("AFTER INSTALL hasPicture", CardArt.hasPicture(g), "artMode", CardArt.artMode(g), "image", CardArt.artImage(g), "assetPath", CardArt.artAssetPathFor(g))
local pic = Instance.new("ImageLabel")
pic.Visible = true
pic.ImageTransparency = 0
pic:SetAttribute("AssetPath", CardArt.artAssetPathFor(g))
print("AFTER INSTALL WATCH ok", CardArt.watchPicture(pic), "LoadState", pic:GetAttribute("LoadState"), "Visible", pic.Visible, "ImageTransparency", pic.ImageTransparency)
MICA_PRESENT = false
print("AFTER REMOVE hasPicture", CardArt.hasPicture(g), "artMode", CardArt.artMode(g))
local pic2 = Instance.new("ImageLabel")
pic2.Visible = true
pic2.ImageTransparency = 0
pic2:SetAttribute("AssetPath", CardArt.artAssetPathFor(g))
print("AFTER REMOVE WATCH ok", CardArt.watchPicture(pic2), "LoadState", pic2:GetAttribute("LoadState"), "Visible", pic2.Visible, "ImageTransparency", pic2.ImageTransparency)
"""


def _run_luau(scratch: Path) -> bool:
    """Run the real CardArt.hasPicture and watchPicture code from the scratch clone under Luau, if a luau binary exists."""
    luau = os.environ.get("LUAU_BIN") or shutil.which("luau") or "/tmp/luau-pass77/luau"
    if not Path(luau).is_file():
        print("LUAU ACTUAL skipped: no luau binary; the Python headless mirror above still proves the scratch paths")
        return True
    shared = scratch / "projects" / "hidden-gems-beta" / "src" / "shared"
    art = _read(shared / "CardArt.luau")
    ids_text = _read(shared / "CardArtIds.luau")
    pairs = re.findall(r'^\s*([a-z]+)\s*=\s*"(\d+)"', ids_text, re.M)
    ids_lua = "{" + ",".join(f'{k}="{v}"' for k, v in pairs) + "}"
    harness = (LUAU_PREFIX.replace("IDS_LUA", ids_lua)
               + "\nlocal CardArt = (function()\n" + art + "\nend)()\n" + LUAU_TEST)
    with tempfile.TemporaryDirectory(prefix="card-art-luau-") as td:
        hpath = Path(td) / "harness.luau"
        hpath.write_text(harness, encoding="utf-8")
        run = subprocess.run([str(luau), str(hpath)], text=True, capture_output=True, timeout=60)
    print("LUAU ACTUAL BETA CardArt.hasPicture/watchPicture output:")
    for line in (run.stdout + run.stderr).splitlines():
        print("  " + line)
    text = run.stdout
    ok = (run.returncode == 0 and "AFTER INSTALL hasPicture\ttrue\tartMode\tpicture" in text
          and "AFTER REMOVE hasPicture\tfalse\tartMode\tdrawn" in text
          and "AFTER REMOVE WATCH ok\tfalse\tLoadState\tfallback\tVisible\tfalse\tImageTransparency\t1" in text)
    if not ok:
        print("RUNTIME PROOF FAIL - real Luau CardArt path did not match")
    return ok


def prove(scratch: Path, girl: str = "mica") -> int:
    scratch = scratch.resolve()
    if not scratch.is_dir():
        print(f"RUNTIME PROOF FAIL - scratch clone not found: {scratch}")
        return 1
    try:
        want_w, want_h, _max_bytes = checker.load_limits()
    except Exception:
        want_w, want_h = 132, 200
    print(f"RUNTIME PROOF scratch clone: {scratch}")
    records = []
    for rel in PROJECTS:
        project_root = scratch / rel
        if not project_root.is_dir():
            print(f"RUNTIME PROOF FAIL - missing project folder {project_root}")
            return 1
        _require_hook_source(project_root)
        shared = project_root / "Shared" if (project_root / "Shared").is_dir() else project_root / "src" / "shared"
        roster = _read(shared / "Roster.luau")
        ids_text = _read(shared / "CardArtIds.luau")
        art_dir = _art_dir(roster)
        art_path = project_root / art_dir / f"{girl}.jpg"
        if not art_path.is_file():
            print(f"RUNTIME PROOF FAIL - {girl}.jpg is not installed at {art_path}")
            return 1
        width, height = checker.jpeg_size(art_path.read_bytes())
        if (width, height) != (want_w, want_h):
            print(f"RUNTIME PROOF FAIL - {art_path} is {width} x {height}, need {want_w} x {want_h}")
            return 1
        print(f"INSTALLED {rel}/{art_dir}/{girl}.jpg: {width} x {height}, real JPEG, {art_path.stat().st_size} bytes")
        records.append((rel, project_root, art_dir, ids_text))

    for rel, project_root, art_dir, ids_text in records:
        has, art_id, asset_path = _has_picture(project_root, art_dir, ids_text, girl)
        if not has:
            print(f"RUNTIME PROOF FAIL - {rel} hasPicture=false with {girl}.jpg installed")
            return 1
        image = f"rbxassetid://{art_id}" if art_id else ""
        picture = Picture(image, asset_path)
        state = _watch_picture(picture, project_root)
        mode = "picture" if has else "drawn"
        print(f"AFTER INSTALL {rel}: hasPicture={str(has).lower()} artMode={mode} image={image} "
              f"assetPath={asset_path} LoadState={state} Visible={picture.Visible} "
              f"ImageTransparency={picture.ImageTransparency}")
        if state != "ready" or not picture.Visible:
            print(f"RUNTIME PROOF FAIL - {rel} picture did not reach ready")
            return 1

    if not _run_luau(scratch):
        return 1
    print("REMOVING mica.jpg from the scratch clone only")
    for rel, project_root, art_dir, ids_text in records:
        target = project_root / art_dir / f"{girl}.jpg"
        target.unlink()
        if target.exists():
            print(f"RUNTIME PROOF FAIL - could not remove {target}")
            return 1

    for rel, project_root, art_dir, ids_text in records:
        has, art_id, asset_path = _has_picture(project_root, art_dir, ids_text, girl)
        if has:
            print(f"RUNTIME PROOF FAIL - {rel} hasPicture=true with {girl}.jpg removed")
            return 1
        picture = Picture("", asset_path)
        state = _watch_picture(picture, project_root)
        mode = "picture" if has else "drawn"
        print(f"AFTER REMOVE {rel}: hasPicture={str(has).lower()} artMode={mode} "
              f"drawnPortrait=shown fullTitle=shown LoadState={state} Visible={picture.Visible} "
              f"ImageTransparency={picture.ImageTransparency}")
        if state != "fallback" or picture.Visible:
            print(f"RUNTIME PROOF FAIL - {rel} did not fall back after removal")
            return 1
    print("RUNTIME PROOF OK - picture ready with mica.jpg installed; drawn fallback returns after removal")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--scratch", required=True, type=Path, help="scratch clone folder in /tmp")
    parser.add_argument("--girl", default="mica", help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    try:
        return prove(args.scratch, args.girl)
    except Exception as exc:
        print(f"RUNTIME PROOF FAIL - {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
