"""Shared helpers for NPC Audit Pass 70 (TEST ONLY)."""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from scripts.test import npc_v794_helpers as H
from scripts.test import npc_text_audit as A

ROOT = H.ROOT
BETA = H.BETA
MAP = H.MAP
PAIRS = {
    "TownFolk": (BETA / "server" / "TownFolk.luau", MAP / "Server" / "TownFolk.luau"),
    "NpcTalk": (BETA / "server" / "NpcTalk.luau", MAP / "Server" / "NpcTalk.luau"),
    "TalkBox": (BETA / "client" / "TalkBox.luau", MAP / "Client" / "TalkBox.luau"),
    "DeepWell": (BETA / "server" / "DeepWell.luau", MAP / "Server" / "DeepWell.luau"),
    "DeepWellClient": (BETA / "client" / "DeepWellClient.luau", MAP / "Client" / "DeepWellClient.luau"),
    "Guidance": (BETA / "server" / "Guidance.luau", MAP / "Server" / "Guidance.luau"),
    "GuidanceHud": (BETA / "client" / "GuidanceHud.luau", MAP / "Client" / "GuidanceHud.luau"),
    "People": (BETA / "server" / "People.luau", MAP / "Server" / "People.luau"),
}


def luau_binary() -> str | None:
    for candidate in (
        ROOT / ".tools" / "luau", ROOT / ".tools" / "luau.exe",
        ROOT / ".tools" / "dl" / "luau" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau.exe",
    ):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def run_luau(source: str) -> tuple[int, str]:
    binary = luau_binary()
    if not binary:
        raise AssertionError("real Luau binary missing on PATH or .tools")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "spec.luau"
        path.write_text(source, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    return run.returncode, run.stdout + run.stderr


def both(kind: str) -> tuple[Path, Path]:
    return PAIRS[kind]


def same_copy(kind: str) -> str:
    beta, map_path = both(kind)
    b = H.text(beta)
    m = H.text(map_path)
    assert b == m, f"{kind} BETA and map copies differ"
    return b


def check_lines(kind: str, needles: tuple[str, ...], absent: tuple[str, ...] = ()) -> None:
    src = same_copy(kind)
    for needle in needles:
        assert needle in src, f"{kind}: missing {needle!r}"
    for old in absent:
        assert old not in src, f"{kind}: old text still present {old!r}"


def guidance_queue_source() -> str:
    src = same_copy("Guidance")
    start = src.index("local HINT_GAP_SECONDS = 3")
    end = src.index("local function dropHintQueue")
    return src[start:end]


def run_guidance_queue(sequence: list[str]) -> dict:
    binary = luau_binary()
    if not binary:
        raise AssertionError("real Luau binary missing on PATH or .tools")
    shim = r"""
local attrs = {}
local events = {}
local pending = {}
local player = { Parent = true }
function player:GetAttribute(name) return attrs[name] end
function typeof(v)
  if v == player then return "Instance" end
  return type(v)
end
local function setIf(p, name, value)
  if attrs[name] ~= value then
    attrs[name] = value
    if name == "Q_NpcHint" then table.insert(events, value) end
  end
end
local task = { delay = function(seconds, fn) table.insert(pending, fn) end }
"""
    body = guidance_queue_source()
    body = body.replace("local function dropHintQueue", "local function __unusedDrop")
    # Add state accessor before the dropped tail.
    body += "\nlocal function __state() return hintQueues, hintBusy end\n"
    lua_seq = ", ".join(f'"{item}"' for item in sequence)
    tail = f"""
local seq = {{ {lua_seq} }}
for _, text in ipairs(seq) do queueHint(player, text) end
local before = __state()
local queuedBefore = before and before[player] and table.concat(before[player], "|") or ""
local guard = 0
while #pending > 0 and guard < 10 do
  guard += 1
  local fn = table.remove(pending, 1)
  fn()
end
print("EVENTS=" .. table.concat(events, "|"))
print("QUEUED=" .. queuedBefore)
"""
    code = shim + body + tail
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "spec.luau"
        path.write_text(code, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    out = run.stdout + run.stderr
    assert run.returncode == 0, out
    result = {}
    for line in out.splitlines():
        if line.startswith("EVENTS="):
            raw = line[len("EVENTS="):]
            result["events"] = raw.split("|") if raw else []
        elif line.startswith("QUEUED="):
            raw = line[len("QUEUED="):]
            result["queued"] = raw.split("|") if raw else []
    return result


def ready_rejoin_model(load_sets_last_dust: bool) -> dict:
    """Run the DeepWell ready threshold over a rejoin with the current balance already over cost."""
    binary = luau_binary()
    if not binary:
        raise AssertionError("real Luau binary missing on PATH or .tools")
    init = "wallet" if load_sets_last_dust else "nil"
    code = f"""
local COST = 50
local wallet = 80
local lastDust = {init}
local fired = 0
local function push()
  local before = lastDust
  if type(before) ~= "number" or before ~= before or math.abs(before) == math.huge then before = 0 end
  lastDust = wallet
  if before < COST and wallet >= COST then fired += 1 end
end
push()
print("FIRED=" .. tostring(fired))
print("LAST=" .. tostring(lastDust))
"""
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "spec.luau"
        path.write_text(code, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    out = run.stdout + run.stderr
    assert run.returncode == 0, out
    fired = int(re.search(r"FIRED=(\d+)", out).group(1))
    return {"fired": fired}


def audit_report() -> dict:
    return A.audit()
