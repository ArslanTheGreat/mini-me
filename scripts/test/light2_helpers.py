"""Shared helpers for the lighting audit pass 2 round tests (BETA + HL/LM map copies)."""
from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"

MAX_LUMA = 0.60
MAX_BRIGHTNESS = 1.6
MAX_RANGE = 40.0


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def code_only(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def luma(rgb: tuple[int, int, int]) -> float:
    return (0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]) / 255.0


def rgb_of(source: str, name: str) -> tuple[int, int, int]:
    m = re.search(r"\b%s\s*=\s*Color3\.fromRGB\((\d+),\s*(\d+),\s*(\d+)\)" % re.escape(name), source)
    if not m:
        raise AssertionError(f"{name} not found")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def day_keys(source: str) -> list[dict]:
    rows = []
    for line in source.splitlines():
        if "h =" not in line or "b =" not in line:
            continue

        def triple(key: str) -> tuple[int, int, int]:
            m = re.search(key + r" = \{ (\d+), (\d+), (\d+) \}", line)
            if not m:
                raise AssertionError(f"{key} missing in {line[:90]}")
            return int(m.group(1)), int(m.group(2)), int(m.group(3))

        rows.append({
            "h": float(re.search(r"h = ([0-9.]+)", line).group(1)),
            "b": float(re.search(r"\bb = ([0-9.]+)", line).group(1)),
            "exp": float(re.search(r"exp = ([0-9.]+)", line).group(1)),
            "amb": triple("amb"),
            "out": triple("out"),
            "top": triple("top"),
            "bot": triple("bot"),
            "atmo": triple("atmo"),
            "decay": triple("decay"),
            "fog": triple("fog"),
            "den": float(re.search(r"den = ([0-9.]+)", line).group(1)),
            "haze": float(re.search(r"haze = ([0-9.]+)", line).group(1)),
        })
    return rows


def luau_binary() -> str | None:
    for candidate in (
        ROOT / ".tools" / "luau",
        ROOT / ".tools" / "luau.exe",
        ROOT / ".tools" / "dl" / "luau" / "luau",
        ROOT / ".tools" / "dl" / "luau" / "luau.exe",
        ROOT / ".tools" / "dl" / "luau-win" / "luau.exe",
    ):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def run_luau(spec: str) -> tuple[int, str]:
    binary = luau_binary()
    if not binary:
        raise LookupError("no luau binary")
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "spec.luau"
        path.write_text(spec, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    return run.returncode, (run.stdout + run.stderr).strip()


MOCK_PREAMBLE = r"""
local function colour(r, g, b)
	return { R = r, G = g, B = b, __color = true }
end
local Color3 = { new = function(r, g, b) return colour(r, g, b) end }
local Enum = { Material = { Neon = "Neon", Glass = "Glass", SmoothPlastic = "SmoothPlastic", Glass2 = "Glass" } }
local realTypeof = typeof
local typeof = function(x)
	if type(x) == "table" and x.__inst then return "Instance" end
	if type(x) == "table" and x.__color then return "Color3" end
	return realTypeof(x)
end
local ALL = {}
local workspace = { __inst = true, Name = "Workspace", attrs = {} }
function workspace:GetAttribute(k) return self.attrs[k] end
function workspace:SetAttribute(k, v) self.attrs[k] = v end
function workspace:GetDescendants() return ALL end
function workspace:IsA() return false end
local function inst(class, name, parent)
	local o = { __inst = true, Class = class, Name = name or "", kids = {}, Parent = nil }
	if class == "Part" then
		o.Color = colour(1, 1, 1)
		o.Material = "SmoothPlastic"
		o.Reflectance = 0
	elseif class == "PointLight" or class == "SpotLight" or class == "SurfaceLight" then
		o.Brightness = 1
		o.Range = 10
	end
	function o:IsA(cls)
		if cls == "BasePart" then return self.Class == "Part" end
		if cls == "Light" then
			return self.Class == "PointLight" or self.Class == "SpotLight" or self.Class == "SurfaceLight"
		end
		return self.Class == cls
	end
	function o:FindFirstChildOfClass(cls)
		for _, k in ipairs(self.kids) do
			if k.Class == cls then return k end
		end
		return nil
	end
	function o:Add(child)
		self.kids[#self.kids + 1] = child
		child.Parent = self
		if child.__inst then ALL[#ALL + 1] = child end
		return child
	end
	o.Parent = parent or workspace
	ALL[#ALL + 1] = o
	if parent then parent:Add(o) end
	o.Parent = parent or workspace
	return o
end
local function part(name, r, g, b, parent)
	local p = inst("Part", name, parent)
	p.Color = colour(r, g, b)
	return p
end
local function want(ok, msg)
	if not ok then error(msg, 2) end
end
local function near(a, b) return math.abs(a - b) < 0.002 end
"""


def moodlight_source() -> str:
    """MoodLight.luau body with its directive and final return stripped, ready to inline."""
    src = text(BETA / "server" / "MoodLight.luau")
    body = re.sub(r"^--!strict\n", "", src)
    body, n = re.subn(r"\nreturn MoodLight\s*$", "\n", body)
    if n != 1:
        raise AssertionError("MoodLight.luau must end with a single return MoodLight")
    return body


def moodlight_spec(probe: str) -> str:
    """A Luau spec: mock Roblox basics, inline the real MoodLight source, then run the probe."""
    return MOCK_PREAMBLE + "\nlocal MoodLight = (function()\n" + moodlight_source() + "\nreturn MoodLight\nend)()\n" + probe
