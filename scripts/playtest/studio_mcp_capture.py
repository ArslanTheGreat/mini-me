#!/usr/bin/env python3
r"""Drive Roblox Studio's built-in MCP server from a real Play-mode capture run.

This is the local, stdio-based client that replaces the old edit-only capture scaffold. It
launches Studio's own MCP launcher, selects the open Studio instance, starts a playtest, walks
the local character to a vein with ``character_navigation``, holds E to mine with real input,
and saves each ``screen_capture`` image. It returns a JSON report and a non-zero exit code when
there is no screenshot or the player's gem count did not change.

Run it on the Windows PC that has Studio open. Studio's MCP server is a local stdio process,
not an HTTP endpoint; no port has to be exposed. The supported launcher is
``%LOCALAPPDATA%\\Roblox\\mcp.bat``. Enable it in Studio under Assistant > MCP Servers before
starting a run.

Examples:
    python scripts/playtest/studio_mcp_capture.py ^
      --place "projects\hidden-gems\build\Hidden Gems.rbxlx" ^
      --out captures\playtest

    python scripts/playtest/studio_mcp_capture.py --studio "Hidden Gems" --keep-playing
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import queue
import re
import shlex
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MCP = r"%LOCALAPPDATA%\Roblox\mcp.bat"
DEFAULT_PROTOCOL = "2024-11-05"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"
EXIT_PASS = 0
EXIT_NEEDS_REVIEW = 3
EXIT_BACKEND = 2


class MCPError(RuntimeError):
    """The MCP process or a tool call failed."""


class MCPToolError(MCPError):
    """A Studio tool returned ``isError: true``."""


class StdioMCPClient:
    """A tiny JSON-RPC 2.0 MCP client for the newline-delimited stdio transport."""

    def __init__(self, command: str, timeout: float = 60.0) -> None:
        self.command = command
        self.timeout = timeout
        self.proc: subprocess.Popen[str] | None = None
        self.messages: queue.Queue[dict[str, Any] | None] = queue.Queue()
        self.stderr_lines: list[str] = []
        self._reader: threading.Thread | None = None
        self._stderr_reader: threading.Thread | None = None
        self._next_id = 0

    def start(self) -> None:
        argv = self._argv()
        if not argv:
            raise MCPError("MCP command is empty")
        try:
            self.proc = subprocess.Popen(
                argv,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                errors="replace",
                bufsize=1,
                cwd=str(ROOT),
                env=os.environ.copy(),
            )
        except FileNotFoundError as exc:
            raise MCPError(f"MCP command not found: {argv[0]}") from exc
        except OSError as exc:
            raise MCPError(f"could not start the MCP command: {exc}") from exc

        self._reader = threading.Thread(target=self._read_stdout, name="mcp-stdout", daemon=True)
        self._reader.start()
        self._stderr_reader = threading.Thread(
            target=self._read_stderr, name="mcp-stderr", daemon=True
        )
        self._stderr_reader.start()

    def _argv(self) -> list[str]:
        command = self.command.strip()
        if not command:
            return []
        if os.name == "nt" and (
            command == DEFAULT_MCP or command.lower() == "mcp.bat" or command.endswith("mcp.bat")
        ):
            expanded = os.path.expandvars(command)
            return ["cmd.exe", "/c", expanded]
        return shlex.split(command, posix=(os.name != "nt"))

    def _read_stdout(self) -> None:
        assert self.proc is not None and self.proc.stdout is not None
        stream = self.proc.stdout
        try:
            for line in stream:
                line = line.strip()
                if not line:
                    continue
                if line.lower().startswith("content-length:"):
                    # Some MCP implementations use LSP-style framing. Studio currently uses
                    # newline framing, but accepting both costs almost nothing.
                    try:
                        length = int(line.split(":", 1)[1].strip())
                    except ValueError:
                        continue
                    while True:
                        header = stream.readline()
                        if not header or header.strip() == "":
                            break
                    payload = stream.read(length)
                    if payload:
                        self._put_payload(payload)
                    continue
                self._put_payload(line)
        finally:
            self.messages.put(None)

    def _put_payload(self, payload: str) -> None:
        try:
            message = json.loads(payload)
        except json.JSONDecodeError:
            return
        if isinstance(message, dict):
            self.messages.put(message)

    def _read_stderr(self) -> None:
        assert self.proc is not None and self.proc.stderr is not None
        for line in self.proc.stderr:
            self.stderr_lines.append(line.rstrip())

    def _send(self, message: dict[str, Any]) -> None:
        if not self.proc or not self.proc.stdin:
            raise MCPError("MCP process is not running")
        try:
            self.proc.stdin.write(json.dumps(message, separators=(",", ":")) + "\n")
            self.proc.stdin.flush()
        except (BrokenPipeError, OSError) as exc:
            raise MCPError(f"MCP process closed its input: {exc}") from exc

    def notify(self, method: str, params: dict[str, Any] | None = None) -> None:
        message: dict[str, Any] = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            message["params"] = params
        self._send(message)

    def request(
        self, method: str, params: dict[str, Any] | None = None, timeout: float | None = None
    ) -> dict[str, Any]:
        self._next_id += 1
        request_id = self._next_id
        message: dict[str, Any] = {"jsonrpc": "2.0", "id": request_id, "method": method}
        if params is not None:
            message["params"] = params
        self._send(message)
        deadline = time.monotonic() + (timeout if timeout is not None else self.timeout)
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise MCPError(f"MCP request timed out: {method}")
            try:
                incoming = self.messages.get(timeout=remaining)
            except queue.Empty as exc:
                raise MCPError(f"MCP request timed out: {method}") from exc
            if incoming is None:
                detail = "\n".join(self.stderr_lines[-8:]).strip()
                suffix = f": {detail}" if detail else ""
                raise MCPError(f"MCP process exited during {method}{suffix}")
            if incoming.get("id") != request_id:
                continue
            if "error" in incoming:
                raise MCPError(f"{method}: {incoming['error']}")
            result = incoming.get("result")
            return result if isinstance(result, dict) else {}

    def initialize(self) -> dict[str, Any]:
        result = self.request(
            "initialize",
            {
                "protocolVersion": DEFAULT_PROTOCOL,
                "capabilities": {},
                "clientInfo": {"name": "hidden-gems-playtest", "version": "1.0"},
            },
        )
        self.notify("notifications/initialized")
        return result

    def list_tools(self) -> list[dict[str, Any]]:
        result = self.request("tools/list", {})
        tools = result.get("tools")
        return [tool for tool in tools if isinstance(tool, dict)] if isinstance(tools, list) else []

    def call_tool(self, name: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
        result = self.request(
            "tools/call", {"name": name, "arguments": arguments or {}}, timeout=self.timeout
        )
        if result.get("isError"):
            raise MCPToolError(f"{name}: {result_text(result) or 'tool failed'}")
        return result

    def close(self) -> None:
        proc = self.proc
        self.proc = None
        if proc is None:
            return
        try:
            if proc.stdin:
                proc.stdin.close()
        except OSError:
            pass
        try:
            proc.terminate()
            proc.wait(timeout=4)
        except (OSError, subprocess.TimeoutExpired):
            try:
                proc.kill()
            except OSError:
                pass
        for stream in (proc.stdout, proc.stderr):
            try:
                if stream:
                    stream.close()
            except OSError:
                pass


def result_text(result: dict[str, Any]) -> str:
    chunks: list[str] = []
    for item in result.get("content") or []:
        if isinstance(item, dict) and item.get("type") == "text":
            chunks.append(str(item.get("text", "")))
    structured = result.get("structuredContent")
    if structured and not chunks:
        chunks.append(json.dumps(structured, ensure_ascii=False))
    return "\n".join(chunks).strip()


def json_from_text(value: str) -> Any:
    value = value.strip()
    if not value:
        return None
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return None


def studios_from_result(result: dict[str, Any]) -> list[dict[str, Any]]:
    payload = json_from_text(result_text(result))
    if isinstance(payload, dict):
        rows = payload.get("studios")
        if isinstance(rows, list):
            return [row for row in rows if isinstance(row, dict)]
        if payload.get("id") or payload.get("studio_id"):
            return [payload]
    if isinstance(payload, list):
        return [row for row in payload if isinstance(row, dict)]
    return []


def studio_id_of(row: dict[str, Any]) -> str:
    return str(row.get("id") or row.get("studio_id") or row.get("studioId") or "").strip()


def wait_for_studios(
    client: StdioMCPClient, seconds: float = 45.0
) -> list[dict[str, Any]]:
    deadline = time.monotonic() + seconds
    last: list[dict[str, Any]] = []
    while time.monotonic() < deadline:
        listed = client.call_tool("list_roblox_studios", {})
        last = studios_from_result(listed)
        if last:
            return last
        time.sleep(2.0)
    return last


def choose_studio(
    studios: list[dict[str, Any]],
    studio: str,
    place: str | None,
    allow_any: bool = False,
) -> dict[str, Any]:
    rows = [row for row in studios if studio_id_of(row)]
    if not rows:
        raise MCPError(
            "no Studio instance is connected. Open the place in Studio and enable "
            "Assistant > MCP Servers > 'Enable Studio as MCP server'."
        )
    wanted = studio.strip().lower()
    if wanted:
        matches = []
        for row in rows:
            haystack = " ".join(
                str(row.get(key, ""))
                for key in ("name", "id", "studio_id", "place_id", "placeId")
            ).lower()
            if wanted in haystack:
                matches.append(row)
        if not matches:
            names = ", ".join(str(row.get("name", studio_id_of(row))) for row in rows)
            raise MCPError(f"no Studio matches {studio!r}. Connected: {names}")
        rows = matches
    elif place and not allow_any:
        stem = Path(place).stem.lower()
        matches = [row for row in rows if stem in str(row.get("name", "")).lower()]
        if not matches:
            names = ", ".join(str(row.get("name", studio_id_of(row))) for row in rows)
            raise MCPError(
                f"no connected Studio name matches {Path(place).name!r}; connected: {names}. "
                "Open the built place in Studio, or pass --allow-any-studio to override."
            )
        rows = matches
    if len(rows) != 1:
        names = ", ".join(str(row.get("name", studio_id_of(row))) for row in rows)
        raise MCPError(f"more than one Studio is connected: {names}. Pass --studio or --studio-id.")
    return rows[0]


def schema_properties(tool: dict[str, Any]) -> dict[str, Any]:
    schema = tool.get("inputSchema")
    if not isinstance(schema, dict):
        return {}
    properties = schema.get("properties")
    return properties if isinstance(properties, dict) else {}


def schema_key(properties: dict[str, Any], *candidates: str) -> str | None:
    for candidate in candidates:
        if candidate in properties:
            return candidate
    return None


def keyboard_actions(tool: dict[str, Any], hold_seconds: float) -> list[dict[str, Any]]:
    """Build the Studio schema's own keyboard action shape, not a guessed one."""
    properties = schema_properties(tool)
    actions_schema = properties.get("actions")
    if isinstance(actions_schema, dict):
        items = actions_schema.get("items")
        if isinstance(items, dict) and isinstance(items.get("properties"), dict):
            properties = items["properties"]
    action_key = schema_key(properties, "action", "type", "kind") or "action"
    key_key = schema_key(properties, "key_code", "key", "keys") or "key_code"
    wait_key = schema_key(properties, "wait_time", "wait_time_ms", "duration_ms", "wait")
    wait_ms = wait_key is not None and wait_key.lower().endswith("ms")
    actions: list[dict[str, Any]] = [
        {action_key: "keyDown", key_key: "E"},
        {
            action_key: "wait",
            wait_key or "wait_time": round(hold_seconds * 1000) if wait_ms else hold_seconds,
        },
        {action_key: "keyUp", key_key: "E"},
    ]
    return actions


def image_bytes(result: dict[str, Any]) -> list[tuple[bytes, str]]:
    images: list[tuple[bytes, str]] = []
    for item in result.get("content") or []:
        if not isinstance(item, dict) or item.get("type") != "image":
            continue
        data = item.get("data")
        if not isinstance(data, str):
            continue
        try:
            payload = base64.b64decode(data)
        except (ValueError, TypeError):
            continue
        mime = str(item.get("mimeType") or "image/png")
        images.append((payload, mime))
    return images


def save_capture(result: dict[str, Any], out_dir: Path, stem: str) -> list[Path]:
    saved: list[Path] = []
    for index, (payload, _mime) in enumerate(image_bytes(result), 1):
        if payload.startswith(PNG_MAGIC):
            suffix = ".png"
        elif payload.startswith(JPEG_MAGIC):
            suffix = ".jpg"
        else:
            # A malformed or non-image payload must not count as photographic evidence.
            continue
        path = out_dir / f"{stem}-{index}{suffix}"
        path.write_bytes(payload)
        saved.append(path)
    return saved


def capture(
    client: StdioMCPClient,
    studio_id: str,
    out_dir: Path,
    stem: str,
    counter: list[int],
    steps: list[dict[str, Any]],
) -> list[Path]:
    counter[0] += 1
    capture_id = f"ScreenCapture_{counter[0]}"
    try:
        result = client.call_tool(
            "screen_capture", {"capture_id": capture_id, "studio_id": studio_id}
        )
    except MCPError as exc:
        steps.append({"step": stem, "ok": False, "error": str(exc)})
        return []
    paths = save_capture(result, out_dir, stem)
    steps.append(
        {
            "step": stem,
            "ok": bool(paths),
            "capture_id": capture_id,
            "files": [str(path) for path in paths],
        }
    )
    return paths


def client_luau(code: str, studio_id: str, client: StdioMCPClient) -> str:
    result = client.call_tool(
        "execute_luau",
        {"code": code, "datamodel_type": "Client", "studio_id": studio_id},
    )
    return result_text(result)


def server_luau(code: str, studio_id: str, client: StdioMCPClient) -> str:
    result = client.call_tool(
        "execute_luau",
        {"code": code, "datamodel_type": "Server", "studio_id": studio_id},
    )
    return result_text(result)


CHARACTER_CODE = """
local p = game:GetService("Players").LocalPlayer
local c = p.Character or p.CharacterAdded:Wait()
c:WaitForChild("Humanoid")
local tool = p:FindFirstChild("Backpack") and p.Backpack:FindFirstChild("Pickaxe")
if not tool then tool = c:FindFirstChild("Pickaxe") end
local root = c:FindFirstChild("HumanoidRootPart")
local pos = root and root.Position or Vector3.zero
return string.format("character=ok pos=%.1f,%.1f,%.1f pickaxe=%s", pos.X, pos.Y, pos.Z, tostring(tool ~= nil))
"""

STATUS_CODE = """
local p = game:GetService("Players").LocalPlayer
local gems = p:GetAttribute("Gems")
local collection = p:GetAttribute("Collection")
local last = p:GetAttribute("LastFindEvent")
return string.format("gems=%s collection=%s last=%s", tostring(gems), tostring(collection), tostring(last))
"""

EQUIP_CODE = """
local p = game:GetService("Players").LocalPlayer
local c = p.Character
if not c then return "no character" end
local h = c:FindFirstChildOfClass("Humanoid")
local tool = c:FindFirstChild("Pickaxe")
if not tool then
    local backpack = p:FindFirstChild("Backpack")
    tool = backpack and backpack:FindFirstChild("Pickaxe")
end
if tool and h then
    h:EquipTool(tool)
    return "equipped=" .. tool.Name
end
return "pickaxe missing"
"""

MINER_CODE = """
local world = workspace:FindFirstChild("HiddenGemsWorld")
if not world then return "world missing" end
local miner = world:FindFirstChild("MicaTheMiner")
if not miner then return "miner missing" end
local h = miner:FindFirstChildOfClass("Humanoid")
local root = miner:FindFirstChild("HumanoidRootPart")
local pos = root and root.Position or Vector3.zero
return string.format("miner=ok humanoid=%s pos=%.1f,%.1f,%.1f", tostring(h ~= nil), pos.X, pos.Y, pos.Z)
"""


def number_after(text: str, key: str) -> int | None:
    match = re.search(rf"\b{re.escape(key)}=(\d+)", text)
    return int(match.group(1)) if match else None


def wait_for_character(
    client: StdioMCPClient, studio_id: str, steps: list[dict[str, Any]], seconds: float = 18
) -> str:
    deadline = time.monotonic() + seconds
    last = ""
    while time.monotonic() < deadline:
        try:
            last = client_luau(CHARACTER_CODE, studio_id, client)
            if "character=ok" in last:
                steps.append({"step": "character", "ok": True, "result": last})
                return last
        except MCPError as exc:
            last = str(exc)
        time.sleep(1.2)
    steps.append({"step": "character", "ok": False, "result": last})
    raise MCPError(f"the local player character never became available: {last}")


def run_capture(args: argparse.Namespace) -> int:
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    report_path = out_dir / "playtest-report.json"
    steps: list[dict[str, Any]] = []
    captures: list[Path] = []
    report: dict[str, Any] = {
        "ok": False,
        "backend": "roblox-studio-mcp-stdio",
        "place": args.place,
        "studio_id": None,
        "steps": steps,
        "captures": [],
        "gems_before": None,
        "gems_after": None,
        "mining_verified": False,
        "console_errors": [],
        "error": None,
    }
    client = StdioMCPClient(args.mcp_cmd or os.environ.get("ROBLOX_MCP_CMD", DEFAULT_MCP), args.timeout)
    capture_counter = [0]
    studio_id: str | None = None
    started = False

    def finish(code: int) -> int:
        report["captures"] = [str(path) for path in captures]
        report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(f"studio-mcp-capture: {'pass' if report['ok'] else 'FAIL'} -> {report_path}")
        if report["error"]:
            print(f"  {report['error']}", file=sys.stderr)
        return code

    try:
        client.start()
        client.initialize()
        tools = client.list_tools()
        for _ in range(5):
            if tools:
                break
            time.sleep(1.5)
            tools = client.list_tools()
        names = {str(tool.get("name", "")) for tool in tools}
        if not names:
            raise MCPError(
                "Studio MCP returned no tools. Open Studio and enable Assistant > MCP Servers > "
                "'Enable Studio as MCP server', then rerun."
            )
        if "screen_capture" not in names:
            raise MCPError(
                "Studio MCP did not advertise screen_capture. Is Studio open and MCP enabled?"
            )
        if args.studio_id:
            studio_id = args.studio_id
            report["studio_id"] = studio_id
        else:
            chosen = choose_studio(
                wait_for_studios(client, args.studio_wait),
                args.studio,
                args.place,
                args.allow_any_studio,
            )
            studio_id = studio_id_of(chosen)
            report["studio_id"] = studio_id
            report["studio_name"] = chosen.get("name")
            steps.append({"step": "select_studio", "ok": True, "studio_id": studio_id})

        state = client.call_tool("get_studio_state", {"studio_id": studio_id})
        steps.append({"step": "studio_state_before", "ok": True, "result": result_text(state)})

        try:
            client.call_tool("start_stop_play", {"is_start": True, "studio_id": studio_id})
            started = True
            steps.append({"step": "play", "ok": True})
        except MCPError as exc:
            steps.append({"step": "play", "ok": False, "error": str(exc)})
            raise

        time.sleep(args.startup_wait)
        character = wait_for_character(client, studio_id, steps)
        report["character"] = character

        # A clean spawn shot, then the walk to the nearest vein.
        captures.extend(capture(client, studio_id, out_dir, "spawn", capture_counter, steps))
        for index, (x, y, z) in enumerate(((4, 3, 9), (4, 3, 6)), 1):
            try:
                result = client.call_tool(
                    "character_navigation",
                    {
                        "x": x,
                        "y": y,
                        "z": z,
                        "speed_multiplier": 1.4,
                        "datamodel_type": "Client",
                        "studio_id": studio_id,
                    },
                )
                steps.append(
                    {"step": f"walk_{index}", "ok": True, "result": result_text(result)}
                )
            except MCPError as exc:
                steps.append({"step": f"walk_{index}", "ok": False, "error": str(exc)})
            time.sleep(1.1)

        captures.extend(capture(client, studio_id, out_dir, "at-vein", capture_counter, steps))
        equipped_ok = False
        try:
            equipped = client_luau(EQUIP_CODE, studio_id, client)
            equipped_ok = "equipped=" in equipped
            steps.append({"step": "equip", "ok": equipped_ok, "result": equipped})
        except MCPError as exc:
            equipped = ""
            steps.append({"step": "equip", "ok": False, "error": str(exc)})
        report["equipped"] = equipped
        report["equipped_ok"] = equipped_ok

        before = client_luau(STATUS_CODE, studio_id, client)
        report["gems_before"] = number_after(before, "gems")
        steps.append({"step": "status_before", "ok": True, "result": before})

        keyboard_tool = next(
            (tool for tool in tools if tool.get("name") == "user_keyboard_input"), None
        )
        if keyboard_tool is None:
            raise MCPError("Studio MCP did not advertise user_keyboard_input")
        actions = keyboard_actions(keyboard_tool, 1.1)
        try:
            result = client.call_tool(
                "user_keyboard_input",
                {
                    "actions": actions,
                    "datamodel_type": "Client",
                    "studio_id": studio_id,
                },
            )
            steps.append({"step": "mine_hold_e", "ok": True, "result": result_text(result)})
        except MCPError as exc:
            steps.append({"step": "mine_hold_e", "ok": False, "error": str(exc)})

        # A click is the Tool's second binding. Try it if holding E did not register a find.
        time.sleep(1.2)
        after = client_luau(STATUS_CODE, studio_id, client)
        after_gems = number_after(after, "gems")
        if after_gems is not None and (report["gems_before"] is None or after_gems <= report["gems_before"]):
            try:
                result = client.call_tool(
                    "user_mouse_input",
                    {
                        "actions": [
                            {"action": "move", "x": 640, "y": 400},
                            {"action": "click", "button": "Left"},
                            {"action": "wait", "wait_time": 900},
                        ],
                        "datamodel_type": "Client",
                        "studio_id": studio_id,
                    },
                )
                steps.append({"step": "mine_click", "ok": True, "result": result_text(result)})
            except MCPError as exc:
                steps.append({"step": "mine_click", "ok": False, "error": str(exc)})
            time.sleep(1.0)
            after = client_luau(STATUS_CODE, studio_id, client)
            after_gems = number_after(after, "gems")

        report["gems_after"] = after_gems
        steps.append({"step": "status_after", "ok": True, "result": after})
        report["mining_verified"] = (
            report["gems_before"] is not None
            and report["gems_after"] is not None
            and report["gems_after"] > report["gems_before"]
        )
        captures.extend(capture(client, studio_id, out_dir, "after-mining", capture_counter, steps))

        try:
            console = client.call_tool("get_console_output", {"studio_id": studio_id})
            console_text = result_text(console)
            report["console"] = console_text[-6000:]
            report["console_errors"] = [
                line
                for line in console_text.splitlines()
                if re.search(r"\b(error|exception|stack trace)\b", line, re.IGNORECASE)
            ]
            steps.append({"step": "console", "ok": True})
        except MCPError as exc:
            steps.append({"step": "console", "ok": False, "error": str(exc)})

        miner_ok = False
        try:
            report["miner"] = server_luau(MINER_CODE, studio_id, client)
            miner_ok = "miner=ok" in report.get("miner", "")
            steps.append(
                {
                    "step": "miner",
                    "ok": miner_ok,
                    "result": report.get("miner"),
                }
            )
        except MCPError as exc:
            steps.append({"step": "miner", "ok": False, "error": str(exc)})
        report["miner_ok"] = miner_ok

        report["ok"] = (
            bool(captures)
            and equipped_ok
            and miner_ok
            and report["mining_verified"]
            and not report["console_errors"]
        )
        if not captures:
            report["error"] = "no valid PNG/JPEG screenshot was returned by screen_capture"
        elif not equipped_ok:
            report["error"] = "the player's Pickaxe was not equipped, so this is not pickaxe mining"
        elif not miner_ok:
            report["error"] = "MicaTheMiner with a Humanoid was not found in the running place"
        elif not report["mining_verified"]:
            report["error"] = (
                "the player's gem count did not increase; the walk or the E/click mining input "
                "did not reach a vein"
            )
        elif report["console_errors"]:
            report["error"] = f"{len(report['console_errors'])} console error line(s)"
        return finish(EXIT_PASS if report["ok"] else EXIT_NEEDS_REVIEW)
    except (MCPError, OSError, ValueError) as exc:
        report["error"] = str(exc)
        steps.append({"step": "fatal", "ok": False, "error": str(exc)})
        return finish(EXIT_BACKEND)
    finally:
        if started and studio_id and not args.keep_playing:
            try:
                client.call_tool("start_stop_play", {"is_start": False, "studio_id": studio_id})
            except (MCPError, OSError):
                pass
        client.close()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="studio_mcp_capture",
        description="Start a Roblox Studio Play test, walk, mine, and save MCP screenshots.",
    )
    parser.add_argument("--place", help="built place path, used to match the open Studio window")
    parser.add_argument(
        "--out", default="captures/playtest", help="capture and report directory (default: captures/playtest)"
    )
    parser.add_argument("--studio", default="", help="Studio name or place substring to select")
    parser.add_argument(
        "--allow-any-studio",
        action="store_true",
        help="do not require the open Studio name to match --place",
    )
    parser.add_argument("--studio-id", default="", help="exact Studio instance id")
    parser.add_argument(
        "--mcp-cmd",
        default="",
        # argparse treats help as a %-format string; the Windows variable has to be escaped.
        help=f"MCP stdio launcher (default: {DEFAULT_MCP.replace('%', '%%')} or ROBLOX_MCP_CMD)",
    )
    parser.add_argument("--timeout", type=float, default=90.0, help="per-tool timeout in seconds")
    parser.add_argument(
        "--startup-wait", type=float, default=5.0, help="seconds to wait for Play mode to settle"
    )
    parser.add_argument(
        "--studio-wait",
        type=float,
        default=45.0,
        help="seconds to wait for Studio to appear in list_roblox_studios",
    )
    parser.add_argument(
        "--keep-playing",
        action="store_true",
        help="leave the playtest running after the capture (useful for manual inspection)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return run_capture(args)


if __name__ == "__main__":
    raise SystemExit(main())
