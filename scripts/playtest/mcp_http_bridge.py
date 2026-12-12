#!/usr/bin/env python3
"""Give a remote agent eyes on the game: Studio's stdio MCP server, over HTTP.

Roblox Studio's MCP server is a local stdio process on the Windows/macOS desktop that runs
Studio. A cloud build host cannot reach that process, and Open Cloud has no screenshot or
playtest API, so the only way a remote agent can see the viewport is to put the MCP server
behind an URL. That is all this file does. It reuses the JSON-RPC client in
``studio_mcp_capture.py``.

Two halves, one file:

    serve    run on the PC that has Studio open, next to Studio
        python scripts/playtest/mcp_http_bridge.py serve --port 8787 --token SECRET

    capture  run anywhere that can reach that URL (here, or the same PC)
        python scripts/playtest/mcp_http_bridge.py capture --url http://127.0.0.1:8787 \\
            --token SECRET --out captures/start-screen --play --click-play

The bridge speaks JSON-RPC 2.0 over ``POST /rpc`` and answers ``GET /health``. It is not the
MCP Streamable HTTP transport; it is the smallest thing that lets a remote caller reach the
same tools Studio advertises. Calls are serialised, so one client at a time.

Several Studio windows: one bridge per window, one registry, one hub in front. Every command
here takes ``--target`` (place id, universe id, port or a name substring). With one window open
and no target it goes there; with several open and no target it refuses and lists them.
``sessions`` prints that list. ``studio_hub.py`` starts the bridges and the hub; see
``docs/MULTI-STUDIO.md`` and the map at the top of ``studio_hub.py``.

Security: the bridge can run Luau and drive Studio, and a tunnel makes it reachable from the
internet. It binds 127.0.0.1 and refuses to start without a token. Keep the tunnel up only
for the session, then stop both. ``save_place`` is allowed: it is Ctrl+S and never publishes.

Exit codes for ``capture``: 0 screenshots saved and no console error line, 3 screenshots
saved with console errors (read them), 2 no screenshot or backend failure.
"""

from __future__ import annotations

import argparse
import base64
import hmac
import json
import os
import re
import signal
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

PLAYTEST_DIR = Path(__file__).resolve().parent
if str(PLAYTEST_DIR) not in sys.path:
    sys.path.insert(0, str(PLAYTEST_DIR))

# Every request carries this header when a target was named, so one hub can route the call to
# the matching bridge, and a directly-addressed bridge can refuse a call for another one.
TARGET_HEADER = "X-Studio-Target"
_TARGET = ""


def set_target(value: str) -> None:
    global _TARGET
    _TARGET = (value or "").strip()

from studio_mcp_capture import (  # noqa: E402
    DEFAULT_MCP,
    MCPError,
    StdioMCPClient,
    image_bytes,
    result_text,
    studio_id_of,
    studios_from_result,
)

EXIT_PASS = 0
EXIT_BACKEND = 2
EXIT_CONSOLE = 3
ERROR_WORDS = ("error", "exception", "stack trace")

# The start screen is a LocalScript GUI, so it exists only in Play mode. Read the Play
# button's own centre instead of guessing screen coordinates.
PLAY_BUTTON_CODE = """
local players = game:GetService("Players")
local playerGui = players.LocalPlayer and players.LocalPlayer:FindFirstChild("PlayerGui")
if not playerGui then return "missing:playerGui" end
local screen = playerGui:FindFirstChild("HiddenGemsStart")
if not screen then return "missing:HiddenGemsStart" end
local button = screen:FindFirstChild("Play", true)
if not button then return "missing:Play" end
local position = button.AbsolutePosition
local size = button.AbsoluteSize
return string.format(
    "x=%d y=%d w=%d h=%d",
    math.floor(position.X + size.X / 2),
    math.floor(position.Y + size.Y / 2),
    math.floor(size.X),
    math.floor(size.Y)
)
"""

HUD_CODE = """
local players = game:GetService("Players")
local playerGui = players.LocalPlayer and players.LocalPlayer:FindFirstChild("PlayerGui")
if not playerGui then return "missing:playerGui" end
local start = playerGui:FindFirstChild("HiddenGemsStart")
local hud = playerGui:FindFirstChild("HiddenGemsHUD")
return string.format(
    "start=%s hud=%s hud_enabled=%s",
    tostring(start ~= nil),
    tostring(hud ~= nil),
    tostring(hud ~= nil and hud.Enabled)
)
"""

# The world is built by Boot at run time, so Edit mode shows only the old StaticMap. Require
# Boot in Edit once, then save the result as StaticMap: the place file keeps the real geometry
# and the viewport shows it before anyone presses Play. On Play, Boot builds a fresh
# HiddenGemsWorld and removes StaticMap only after that build succeeds, so this preview is
# also the failure fallback instead of a duplicate map.
PREVIEW_BUILD_CODE = """
local Server = game:GetService("ServerScriptService"):FindFirstChild("Server")
local Boot = Server and Server:FindFirstChild("Boot")
if not Boot then return "missing:Boot" end
local world = workspace:FindFirstChild("HiddenGemsWorld")
if not world then
    local ok, err = pcall(require, Boot)
    if not ok then return "error:" .. tostring(err) end
    local deadline = os.clock() + 150
    repeat task.wait(0.5) until workspace:FindFirstChild("HiddenGemsWorld") or os.clock() > deadline
    world = workspace:FindFirstChild("HiddenGemsWorld")
end
if not world then return "missing:HiddenGemsWorld" end
local count = 0
for _ in world:GetDescendants() do count += 1 end
if count < 1000 then return string.format("partial:world=%d", count) end
local old = workspace:FindFirstChild("StaticMap")
if old then old:Destroy() end
world.Name = "StaticMap"
return string.format(
    "world=%d static=renamed version=%s",
    count,
    tostring(world:GetAttribute("BuildVersion"))
)
"""

PREVIEW_OVERVIEW_CODE = """
local camera = workspace.CurrentCamera
if not camera then return "camera=missing" end
pcall(function() camera.CameraType = Enum.CameraType.Scriptable end)
camera.CFrame = CFrame.lookAt(Vector3.new(0, 1700, 3100), Vector3.new(0, 0, 0))
camera.FieldOfView = 70
return "camera=overview"
"""

PREVIEW_HUB_CODE = """
local camera = workspace.CurrentCamera
if not camera then return "camera=missing" end
pcall(function() camera.CameraType = Enum.CameraType.Scriptable end)
camera.CFrame = CFrame.lookAt(Vector3.new(96, 54, 132), Vector3.new(0, 8, 0))
camera.FieldOfView = 70
return "camera=hub"
"""

PREVIEW_VERIFY_CODE = """
local map = workspace:FindFirstChild("StaticMap")
if not map then return "static=MISSING" end
local count = 0
for _ in map:GetDescendants() do count += 1 end
return string.format("static=%d hidden=%s", count, tostring(workspace:FindFirstChild("HiddenGemsWorld") ~= nil))
"""


# ------------------------------------------------------------------------- serve
_PLACE_KEYS = ("placeid", "place_id", "place")
_UNIVERSE_KEYS = ("universeid", "universe_id", "universe")
_NAME_KEYS = ("placename", "place_name", "name", "displayname", "display_name")


def _walk_info(value: Any, info: dict[str, str], depth: int = 0) -> None:
    """Fill place id, universe id and name from free-form Studio state JSON."""
    if depth > 6:
        return
    if isinstance(value, dict):
        for key, item in value.items():
            low = str(key).lower()
            text = str(item) if isinstance(item, (str, int)) else ""
            if text:
                if low in _PLACE_KEYS and text.isdigit() and not info["place_id"]:
                    info["place_id"] = text
                elif low in _UNIVERSE_KEYS and text.isdigit() and not info["universe_id"]:
                    info["universe_id"] = text
                elif low in _NAME_KEYS and not info["name"] and len(text) < 120:
                    info["name"] = text
            if isinstance(item, (dict, list)):
                _walk_info(item, info, depth + 1)
    elif isinstance(value, list):
        for item in value:
            _walk_info(item, info, depth + 1)


def parse_place_info(text: str) -> dict[str, str]:
    """Best-effort identity of the open place from ``get_studio_state`` text."""
    info = {"place_id": "", "universe_id": "", "name": ""}
    try:
        payload = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        payload = None
    if payload is not None:
        _walk_info(payload, info)
    for key, pattern in (
        ("place_id", r"(?:placeId|place_id)\s*[:=]\s*\"?(\d{5,})"),
        ("universe_id", r"(?:universeId|universe_id)\s*[:=]\s*\"?(\d{5,})"),
        ("name", r"(?:placeName|displayName|place)\s*[:=]\s*\"([^\"\n]{1,120})\""),
    ):
        if info[key]:
            continue
        match = re.search(pattern, text or "")
        if match:
            info[key] = match.group(1).strip()
    return info


class Bridge:
    """Own the single stdio MCP process and serialise calls onto it."""

    def __init__(
        self,
        client: StdioMCPClient,
        token: str,
        port: int = 0,
        studio: str = "",
        place_id: str = "",
        universe_id: str = "",
        name: str = "",
    ) -> None:
        self.client = client
        self.token = token
        self.port = port
        self.studio = studio
        self.place_id = place_id
        self.universe_id = universe_id
        self.name = name
        self.windows = 0
        self.lock = threading.Lock()
        self.tools: list[dict[str, Any]] = []

    def public(self) -> dict[str, Any]:
        """The identity this bridge reports on /health and /sessions."""
        return {
            "ok": True,
            "port": self.port,
            "place_id": self.place_id,
            "universe_id": self.universe_id,
            "name": self.name,
            "windows": self.windows,
            "tools": self.names(),
        }

    def describe(self) -> None:
        """Ask Studio which place this window has open. Never fatal: flags still label it."""
        try:
            rows = studios_from_result(self.client.call_tool("list_roblox_studios", {}))
        except (MCPError, OSError):
            return
        self.windows = len(rows)
        if self.studio:
            wanted = self.studio.lower()
            rows = [
                row
                for row in rows
                if wanted
                in " ".join(
                    str(row.get(key, "")) for key in ("name", "id", "studio_id")
                ).lower()
            ]
        if rows and not self.name:
            self.name = str(rows[0].get("name") or "")
        if not rows:
            return
        studio_id = studio_id_of(rows[0])
        if not studio_id:
            return
        try:
            state = result_text(
                self.client.call_tool("get_studio_state", {"studio_id": studio_id})
            )
        except (MCPError, OSError):
            return
        found = parse_place_info(state)
        self.place_id = self.place_id or found["place_id"]
        self.universe_id = self.universe_id or found["universe_id"]
        self.name = self.name or found["name"]

    def start(self) -> None:
        self.client.start()
        self.client.initialize()
        for _ in range(6):
            self.tools = self.client.list_tools()
            if self.tools:
                break
            time.sleep(1.5)
        if not self.tools:
            raise MCPError(
                "Studio MCP advertised no tools. Open Studio and turn on "
                "Assistant > MCP Servers > 'Enable Studio as MCP server'."
            )
        self.describe()

    def names(self) -> list[str]:
        return [str(tool.get("name", "")) for tool in self.tools]

    def handle(self, method: str, params: dict[str, Any]) -> Any:
        with self.lock:
            if method == "tools/list":
                return {"tools": self.tools}
            if method == "tools/call":
                name = str(params.get("name", ""))
                if not name:
                    raise MCPError("tools/call needs a tool name")
                arguments = params.get("arguments")
                result = self.client.call_tool(
                    name, arguments if isinstance(arguments, dict) else {}
                )
                # Studio saves a video on its own PC. Inline that file so the remote
                # caller receives the bytes, not a path it cannot open.
                return inline_local_media(result)
            raise MCPError(f"method not allowed through the bridge: {method}")

    def close(self) -> None:
        self.client.close()


def make_handler(bridge: Bridge) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        server_version = "StudioMCPBridge/1.0"

        def log_message(self, fmt: str, *args: Any) -> None:  # noqa: A003
            sys.stderr.write("bridge " + (fmt % args) + "\n")

        def _authorised(self) -> bool:
            # Header only: a token in the query string would land in the request log.
            header = self.headers.get("Authorization", "")
            bearer = header[7:].strip() if header.lower().startswith("bearer ") else ""
            return bool(bearer) and hmac.compare_digest(bearer, bridge.token)

        def _send(self, code: int, payload: dict[str, Any]) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _target_problem(self) -> str:
            """Refuse a call meant for a different window instead of acting on this one."""
            target = (self.headers.get(TARGET_HEADER) or "").strip()
            if not target:
                return ""
            info = bridge.public()
            values = [
                str(info.get(key) or "")
                for key in ("place_id", "universe_id", "name", "port")
            ]
            wanted = target.lower()
            if any(wanted == value.lower() for value in values if value):
                return ""
            if any(wanted in value.lower() for value in values if value):
                return ""
            listing = ""
            try:
                import studio_hub

                rows = studio_hub.live_sessions(bridge.token, timeout=0.8)
                listing = "\nOpen sessions:\n" + studio_hub.table(rows)
            except (ImportError, OSError, ValueError):
                pass
            return (
                f'target "{target}" is not this bridge (place={info.get("place_id") or "?"}, '
                f'name={info.get("name") or "?"}, port={info.get("port")}).' + listing
            )

        def do_GET(self) -> None:  # noqa: N802
            if not self.path.startswith(("/health", "/sessions")):
                self._send(404, {"error": "use GET /health, GET /sessions or POST /rpc"})
                return
            if not self._authorised():
                self._send(401, {"error": "bad or missing token"})
                return
            if self.path.startswith("/sessions"):
                self._send(200, {"ok": True, "sessions": [bridge.public()]})
                return
            self._send(200, bridge.public())

        def do_POST(self) -> None:  # noqa: N802
            if not self.path.startswith("/rpc"):
                self._send(404, {"error": "use POST /rpc"})
                return
            if not self._authorised():
                self._send(401, {"error": "bad or missing token"})
                return
            problem = self._target_problem()
            if problem:
                self._send(409, {"error": problem})
                return
            length = int(self.headers.get("Content-Length") or 0)
            try:
                message = json.loads(self.rfile.read(length) or b"{}")
            except json.JSONDecodeError:
                self._send(400, {"error": "body is not JSON"})
                return
            request_id = message.get("id")
            method = str(message.get("method", ""))
            params = message.get("params")
            try:
                result = bridge.handle(method, params if isinstance(params, dict) else {})
            except MCPError as exc:
                self._send(
                    200,
                    {
                        "jsonrpc": "2.0",
                        "id": request_id,
                        "error": {"code": -32000, "message": str(exc)},
                    },
                )
                return
            self._send(200, {"jsonrpc": "2.0", "id": request_id, "result": result})

    return Handler


def run_serve(args: argparse.Namespace) -> int:
    if not args.token:
        print(
            "refusing to serve without --token: this endpoint can run Luau and drive Studio",
            file=sys.stderr,
        )
        return EXIT_BACKEND
    client = StdioMCPClient(args.mcp_cmd or DEFAULT_MCP, args.timeout)
    bridge = Bridge(
        client,
        args.token,
        port=args.port,
        studio=args.studio or "",
        place_id=args.place_id or "",
        universe_id=args.universe_id or "",
        name=args.name or "",
    )
    try:
        bridge.start()
    except (MCPError, OSError) as exc:
        print(f"bridge: cannot reach Studio: {exc}", file=sys.stderr)
        return EXIT_BACKEND
    server = ThreadingHTTPServer((args.host, args.port), make_handler(bridge))
    stop_requested = threading.Event()

    def request_stop(signum: int, frame: Any) -> None:
        stop_requested.set()

    # A signal only asks the loop to stop; it never raises inside cleanup.
    signal.signal(signal.SIGTERM, request_stop)
    if hasattr(signal, "SIGBREAK"):
        signal.signal(signal.SIGBREAK, request_stop)

    print(f"bridge: serving {len(bridge.tools)} Studio tools on http://{args.host}:{args.port}", flush=True)
    print(
        "bridge: window place={place} universe={universe} name={name}".format(
            place=bridge.place_id or "?",
            universe=bridge.universe_id or "?",
            name=bridge.name or "(unnamed)",
        )
    )
    print("bridge: save_place is allowed (Ctrl+S, never publishes)")
    print("bridge: Ctrl+C stops it. Do not leave a public tunnel open.")
    worker = threading.Thread(target=server.serve_forever, name="bridge-http", daemon=True)
    worker.start()
    try:
        while not stop_requested.is_set():
            time.sleep(0.2)
    except KeyboardInterrupt:
        pass
    finally:
        try:
            signal.signal(signal.SIGINT, signal.SIG_IGN)
        except (OSError, ValueError):
            pass
        try:
            server.shutdown()
            server.server_close()
            bridge.close()
        except KeyboardInterrupt:
            pass
    print("bridge: stopped")
    return EXIT_PASS


# ----------------------------------------------------------------------- capture
def rpc(url: str, token: str, method: str, params: dict[str, Any], timeout: float) -> Any:
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params})
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
    }
    if _TARGET:
        headers[TARGET_HEADER] = _TARGET
    request = urllib.request.Request(
        url.rstrip("/") + "/rpc",
        data=body.encode("utf-8"),
        headers=headers,
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            payload = json.loads(response.read() or b"{}")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:200]
        raise MCPError(f"HTTP {exc.code} from the bridge: {detail}") from exc
    except urllib.error.URLError as exc:
        raise MCPError(f"cannot reach the bridge at {url}: {exc.reason}") from exc
    if payload.get("error"):
        raise MCPError(str(payload["error"].get("message", payload["error"])))
    return payload.get("result") or {}


# A tunnel blip drops a call, not the Studio session. Retry the same call on the same
# studio_id for up to RETRY_WINDOW_S: a session that answers again is reused as it is.
RETRY_WINDOW_S = 60.0
RETRY_PAUSE_S = 5.0
RETRYABLE_WORDS = (
    "cannot reach the bridge",
    "HTTP 5",
    "no studio is connected",
    "not connected",
    "timed out",
    "connection",
)


def retryable(exc: MCPError) -> bool:
    text = str(exc).lower()
    return any(word in text for word in RETRYABLE_WORDS)


def call(url: str, token: str, timeout: float, tool: str, **arguments: Any) -> dict[str, Any]:
    arguments.setdefault("studio_id", os.environ.get("ROBLOX_MCP_STUDIO_ID", ""))
    deadline = time.monotonic() + RETRY_WINDOW_S
    while True:
        try:
            result = rpc(url, token, "tools/call", {"name": tool, "arguments": arguments}, timeout)
        except MCPError as exc:
            if not retryable(exc) or time.monotonic() + RETRY_PAUSE_S > deadline:
                raise
            time.sleep(RETRY_PAUSE_S)
            continue
        if not result.get("isError"):
            return result
        error = MCPError(f"{tool}: {result_text(result) or 'tool failed'}")
        if not retryable(error) or time.monotonic() + RETRY_PAUSE_S > deadline:
            raise error
        time.sleep(RETRY_PAUSE_S)


def text_of(
    url: str, token: str, timeout: float, code: str, studio_id: str, datamodel: str = "Client"
) -> str:
    result = call(
        url,
        token,
        timeout,
        "execute_luau",
        code=code,
        datamodel_type=datamodel,
        studio_id=studio_id,
    )
    return result_text(result)


def save_images(result: dict[str, Any], out_dir: Path, stem: str) -> list[Path]:
    saved: list[Path] = []
    for index, (payload, _mime) in enumerate(image_bytes(result), 1):
        suffix = ".png" if payload.startswith(b"\x89PNG\r\n\x1a\n") else ".jpg"
        path = out_dir / f"{stem}-{index}{suffix}"
        path.write_bytes(payload)
        saved.append(path)
    return saved


def parse_xy(text: str) -> tuple[int, int] | None:
    values: dict[str, int] = {}
    for part in text.replace(",", " ").split():
        key, _, raw = part.partition("=")
        if key in ("x", "y") and raw.lstrip("-").isdigit():
            values[key] = int(raw)
    if "x" in values and "y" in values:
        return values["x"], values["y"]
    return None


MEDIA_MIME = {
    ".mp4": "video/mp4",
    ".webm": "video/webm",
    ".mov": "video/quicktime",
    ".mkv": "video/x-matroska",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
}
MAX_INLINE_BYTES = 80 * 1024 * 1024


def _local_media(value: str) -> Path | None:
    """Return a readable media file for a path, file:// URI or quoted path."""
    text = value.strip().strip('"')
    if text.startswith("file://"):
        parsed = urllib.parse.urlparse(text)
        text = urllib.parse.unquote(parsed.path)
        if os.name == "nt" and re.match(r"^/[A-Za-z]:", text):
            text = text[1:]
    if not text or "\n" in text:
        return None
    path = Path(text).expanduser()
    try:
        if not path.is_file() or path.suffix.lower() not in MEDIA_MIME:
            return None
        size = path.stat().st_size
    except OSError:
        return None
    if size == 0 or size > MAX_INLINE_BYTES:
        return None
    return path


def _resource_for(path: Path) -> dict[str, Any]:
    return {
        "type": "resource",
        "resource": {
            "uri": path.as_uri(),
            "name": path.name,
            "mimeType": MEDIA_MIME.get(path.suffix.lower(), "application/octet-stream"),
            "blob": base64.b64encode(path.read_bytes()).decode("ascii"),
        },
    }


def _collect_media(value: Any, found: list[Path], seen: set[Path]) -> None:
    if isinstance(value, str):
        path = _local_media(value)
        if path is not None and path not in seen:
            seen.add(path)
            found.append(path)
    elif isinstance(value, dict):
        for item in value.values():
            _collect_media(item, found, seen)
    elif isinstance(value, list):
        for item in value:
            _collect_media(item, found, seen)


def inline_local_media(result: dict[str, Any]) -> dict[str, Any]:
    """Replace local media paths in a tool result with base64 resources.

    ``video_capture`` stops with a JSON handoff that lists artifact paths, so a text
    item must be parsed as JSON as well as tested as a bare path.
    """
    if not isinstance(result, dict):
        return result
    content = result.get("content")
    if not isinstance(content, list):
        content = []
    new_content: list[Any] = []
    seen: set[Path] = set()
    changed = False
    for item in content:
        if not isinstance(item, dict):
            new_content.append(item)
            continue
        found: list[Path] = []
        if item.get("type") == "text":
            raw = str(item.get("text") or "")
            try:
                parsed = json.loads(raw)
            except json.JSONDecodeError:
                parsed = None
            _collect_media(parsed if parsed is not None else raw, found, seen)
        elif item.get("type") == "resource":
            resource = item.get("resource")
            if isinstance(resource, dict) and not resource.get("blob"):
                _collect_media(str(resource.get("uri") or ""), found, seen)
        if found:
            new_content.extend(_resource_for(path) for path in found)
            changed = True
            continue
        new_content.append(item)

    structured = result.get("structuredContent")
    if isinstance(structured, dict):
        found = []
        _collect_media(structured, found, seen)
        if found:
            new_content.extend(_resource_for(path) for path in found)
            changed = True
    if not changed:
        return result
    return {**result, "content": new_content}


def media_bytes(result: dict[str, Any]) -> list[tuple[bytes, str, str]]:
    """Return (payload, mime, name) for every image or resource in a result."""
    items: list[tuple[bytes, str, str]] = []
    for item in result.get("content") or []:
        if not isinstance(item, dict):
            continue
        if item.get("type") == "image" and isinstance(item.get("data"), str):
            try:
                payload = base64.b64decode(item["data"])
            except (ValueError, TypeError):
                continue
            items.append((payload, str(item.get("mimeType") or "image/png"), ""))
        elif item.get("type") == "resource":
            resource = item.get("resource")
            if isinstance(resource, dict) and isinstance(resource.get("blob"), str):
                try:
                    payload = base64.b64decode(resource["blob"])
                except (ValueError, TypeError):
                    continue
                items.append(
                    (
                        payload,
                        str(resource.get("mimeType") or "application/octet-stream"),
                        str(resource.get("name") or ""),
                    )
                )
    return items


def save_media(result: dict[str, Any], out_dir: Path, stem: str) -> list[Path]:
    saved: list[Path] = []
    for index, (payload, mime, name) in enumerate(media_bytes(result), 1):
        suffix = Path(name).suffix.lower()
        if suffix not in MEDIA_MIME:
            suffix = next((key for key, value in MEDIA_MIME.items() if value == mime), "")
        if not suffix:
            if payload.startswith(b"\x89PNG"):
                suffix = ".png"
            elif payload[4:8] == b"ftyp":
                suffix = ".mp4"
            else:
                suffix = ".bin"
        path = out_dir / f"{stem}-{index}{suffix}"
        path.write_bytes(payload)
        saved.append(path)
    return saved


def tool_names(result: dict[str, Any]) -> list[str]:
    return [str(tool.get("name", "")) for tool in result.get("tools") or []]


def missing_target(args: argparse.Namespace) -> bool:
    """True when no bridge URL or token is available from flags or the environment."""
    if args.url and args.token:
        return False
    print(
        "set ROBLOX_MCP_BRIDGE_URL and ROBLOX_MCP_BRIDGE_TOKEN, or pass --url and --token",
        file=sys.stderr,
    )
    return True


def run_check(args: argparse.Namespace) -> int:
    """Confirm the bridge, the Studio connection and screen_capture before a capture."""
    if missing_target(args):
        return EXIT_BACKEND
    try:
        listing = rpc(args.url, args.token, "tools/list", {}, args.timeout)
        names = tool_names(listing)
        print(f"bridge: {len(names)} tools")
        print("screen_capture:", "yes" if "screen_capture" in names else "NO")
        capture_schema = next(
            (
                tool.get("inputSchema") or {}
                for tool in listing.get("tools") or []
                if tool.get("name") == "screen_capture"
            ),
            {},
        )
        capture_props = capture_schema.get("properties") or {}
        print("screen_capture keys:", ", ".join(sorted(capture_props)) or "none")
        if "video_capture" in names:
            print("video_capture: yes (start/stop tool)")
        else:
            print(
                "video_capture:",
                "yes (in screen_capture)"
                if _has_video_trigger(capture_props)
                else "no (use --tool or --arg)",
            )
        studios = studios_from_result(
            call(args.url, args.token, args.timeout, "list_roblox_studios")
        )
        if not studios:
            print("no Studio is connected. Open Studio and enable Assistant > MCP Servers.")
            return EXIT_BACKEND
        for row in studios:
            label = str(row.get("name") or row.get("place") or "")
            print(f"studio: {studio_id_of(row)} {label}".rstrip())
        state = result_text(
            call(
                args.url,
                args.token,
                args.timeout,
                "get_studio_state",
                studio_id=studio_id_of(studios[0]),
            )
        )
        print("state:", state[:500])
    except (MCPError, OSError, ValueError) as exc:
        print(f"check failed: {exc}", file=sys.stderr)
        return EXIT_BACKEND
    return EXIT_PASS if "screen_capture" in names else EXIT_BACKEND


def run_capture(args: argparse.Namespace) -> int:
    if missing_target(args):
        return EXIT_BACKEND
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {
        "ok": False,
        "bridge": args.url,
        "studio_id": None,
        "shots": [],
        "console_errors": [],
        "hud_after_play": None,
        "error": None,
    }
    shots: list[str] = []
    station = args.studio
    studio_id = args.studio_id
    started = False

    def shot(stem: str) -> list[str]:
        counter = len(shots) + 1
        result = call(
            args.url,
            args.token,
            args.timeout,
            "screen_capture",
            capture_id=f"Bridge_{counter}",
            studio_id=studio_id,
        )
        paths = save_images(result, out_dir, stem)
        shots.extend(str(path) for path in paths)
        return [str(path) for path in paths]

    try:
        health = rpc(args.url, args.token, "tools/list", {}, args.timeout)
        names = tool_names(health)
        if "screen_capture" not in names:
            raise MCPError("the bridge did not advertise screen_capture")
        if not studio_id:
            studios = studios_from_result(
                call(args.url, args.token, args.timeout, "list_roblox_studios")
            )
            rows = [row for row in studios if studio_id_of(row)]
            if not rows:
                raise MCPError("no Studio is connected to the bridge")
            if station:
                wanted = station.lower()
                rows = [
                    row
                    for row in rows
                    if wanted
                    in " ".join(str(row.get(key, "")) for key in ("name", "id", "studio_id")).lower()
                ]
                if not rows:
                    raise MCPError(f"no connected Studio matches {station!r}")
            studio_id = studio_id_of(rows[0])
        report["studio_id"] = studio_id
        report["state"] = result_text(
            call(args.url, args.token, args.timeout, "get_studio_state", studio_id=studio_id)
        )

        if args.play:
            call(
                args.url,
                args.token,
                args.timeout,
                "start_stop_play",
                is_start=True,
                studio_id=studio_id,
            )
            started = True
            time.sleep(args.settle)
            report["play_button"] = text_of(args.url, args.token, args.timeout, PLAY_BUTTON_CODE, studio_id)

        # The title sits on the title screen; a second shot after the pop shows it settled.
        report["shots"] += [{"stem": "01-start-screen", "files": shot("01-start-screen")}]
        time.sleep(args.gap)
        report["shots"] += [{"stem": "02-start-screen-settled", "files": shot("02-start-screen-settled")}]

        if args.play and args.click_play:
            report["click"] = click_play(args, studio_id)
            if report["click"].startswith("clicked"):
                time.sleep(args.gap)
                report["hud_after_play"] = text_of(
                    args.url, args.token, args.timeout, HUD_CODE, studio_id
                )
                report["shots"] += [{"stem": "03-after-play", "files": shot("03-after-play")}]
                time.sleep(args.gap)
                report["shots"] += [{"stem": "04-hud", "files": shot("04-hud")}]

        console = result_text(
            call(args.url, args.token, args.timeout, "get_console_output", studio_id=studio_id)
        )
        report["console"] = console[-4000:]
        report["console_errors"] = [
            line
            for line in console.splitlines()
            if any(word in line.lower() for word in ERROR_WORDS)
        ]
    except (MCPError, OSError, ValueError) as exc:
        report["error"] = str(exc)
    finally:
        if started and not args.keep_playing:
            try:
                call(
                    args.url,
                    args.token,
                    args.timeout,
                    "start_stop_play",
                    is_start=False,
                    studio_id=studio_id,
                )
            except (MCPError, OSError):
                pass

    report["ok"] = bool(shots) and not report["error"]
    report_path = out_dir / "capture-report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for path in shots:
        print(path)
    print(f"bridge-capture: {len(shots)} image(s), report -> {report_path}")
    if report["error"]:
        print(f"  error: {report['error']}", file=sys.stderr)
        return EXIT_BACKEND
    if report["console_errors"]:
        print(f"  {len(report['console_errors'])} console error line(s); see the report", file=sys.stderr)
        return EXIT_CONSOLE
    return EXIT_PASS if report["ok"] else EXIT_BACKEND


def run_look(args: argparse.Namespace) -> int:
    """Take N viewport shots through the bridge, with no start-screen assumptions."""
    if missing_target(args):
        return EXIT_BACKEND
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {
        "ok": False,
        "bridge": args.url,
        "studio_id": None,
        "shots": [],
        "console_errors": [],
        "error": None,
    }
    studio_id = args.studio_id
    started = False
    try:
        if not studio_id:
            studios = studios_from_result(
                call(args.url, args.token, args.timeout, "list_roblox_studios")
            )
            rows = [row for row in studios if studio_id_of(row)]
            if not rows:
                raise MCPError("no Studio is connected to the bridge")
            if args.studio:
                wanted = args.studio.lower()
                rows = [
                    row
                    for row in rows
                    if wanted
                    in " ".join(
                        str(row.get(key, "")) for key in ("name", "id", "studio_id")
                    ).lower()
                ]
                if not rows:
                    raise MCPError(f"no connected Studio matches {args.studio!r}")
            studio_id = studio_id_of(rows[0])
        report["studio_id"] = studio_id
        if args.play:
            call(
                args.url,
                args.token,
                args.timeout,
                "start_stop_play",
                is_start=True,
                studio_id=studio_id,
            )
            started = True
            time.sleep(args.settle)
        shots = max(1, min(12, args.shots))
        for index in range(1, shots + 1):
            stem = f"look-{index:02d}"
            result = call(
                args.url,
                args.token,
                args.timeout,
                "screen_capture",
                capture_id=f"Look_{index}",
                studio_id=studio_id,
            )
            paths = save_images(result, out_dir, stem)
            report["shots"].append({"stem": stem, "files": [str(path) for path in paths]})
            if index < shots:
                time.sleep(args.gap)
        console = result_text(
            call(args.url, args.token, args.timeout, "get_console_output", studio_id=studio_id)
        )
        report["console"] = console[-4000:]
        report["console_errors"] = [
            line
            for line in console.splitlines()
            if any(word in line.lower() for word in ERROR_WORDS)
        ]
    except (MCPError, OSError, ValueError) as exc:
        report["error"] = str(exc)
    finally:
        if started and not args.keep_playing:
            try:
                call(
                    args.url,
                    args.token,
                    args.timeout,
                    "start_stop_play",
                    is_start=False,
                    studio_id=studio_id,
                )
            except (MCPError, OSError):
                pass

    report["ok"] = bool(report["shots"]) and not report["error"]
    report_path = out_dir / "look-report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for entry in report["shots"]:
        for path in entry["files"]:
            print(path)
    print(f"bridge-look: {len(report['shots'])} shot(s), report -> {report_path}")
    if report["error"]:
        print(f"  error: {report['error']}", file=sys.stderr)
        return EXIT_BACKEND
    if report["console_errors"]:
        print(
            f"  {len(report['console_errors'])} console error line(s); see the report",
            file=sys.stderr,
        )
        return EXIT_CONSOLE
    return EXIT_PASS if report["ok"] else EXIT_BACKEND


def pick_studio(args: argparse.Namespace) -> str:
    """Return the one Studio this command should drive."""
    studios = studios_from_result(
        call(args.url, args.token, args.timeout, "list_roblox_studios")
    )
    rows = [row for row in studios if studio_id_of(row)]
    if not rows:
        raise MCPError("no Studio is connected to the bridge")
    if args.studio:
        wanted = args.studio.lower()
        rows = [
            row
            for row in rows
            if wanted
            in " ".join(str(row.get(key, "")) for key in ("name", "id", "studio_id")).lower()
        ]
        if not rows:
            raise MCPError(f"no connected Studio matches {args.studio!r}")
    return studio_id_of(rows[0])


def run_preview(args: argparse.Namespace) -> int:
    """Build the run-time world in Edit, capture it, then save the place.

    This is the fix for an empty Edit viewport: the world is created by Boot only when a
    server runs, so a fresh place shows the old StaticMap until someone saves the built
    world into the place file. The save is Ctrl+S, never a publish.
    """
    if missing_target(args):
        return EXIT_BACKEND
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {
        "ok": False,
        "bridge": args.url,
        "studio_id": None,
        "build": None,
        "shots": [],
        "save": None,
        "verify": None,
        "console_errors": [],
        "error": None,
    }
    try:
        studio_id = args.studio_id or pick_studio(args)
        report["studio_id"] = studio_id
        # A running client holds the old world. Stop it before touching Edit. A stop when
        # nothing is playing is not an error; the Edit build is the next real step.
        try:
            call(
                args.url,
                args.token,
                args.timeout,
                "start_stop_play",
                is_start=False,
                studio_id=studio_id,
            )
        except MCPError:
            pass
        time.sleep(args.settle)
        report["build"] = text_of(
            args.url, args.token, args.timeout, PREVIEW_BUILD_CODE, studio_id, datamodel="Edit"
        )
        if report["build"].startswith(("missing:", "error:", "partial:")):
            raise MCPError("preview build failed: " + report["build"])
        if "static=renamed" not in report["build"]:
            raise MCPError("preview build did not produce a savable StaticMap: " + report["build"])
        for index, (stem, code) in enumerate(
            (("01-overview", PREVIEW_OVERVIEW_CODE), ("02-hub", PREVIEW_HUB_CODE)), 1
        ):
            text_of(args.url, args.token, args.timeout, code, studio_id, datamodel="Edit")
            time.sleep(args.gap)
            result = call(
                args.url,
                args.token,
                args.timeout,
                "screen_capture",
                capture_id=f"Preview_{index}",
                studio_id=studio_id,
            )
            files = save_images(result, out_dir, stem)
            if not files:
                raise MCPError(f"screen_capture returned no image for {stem}")
            report["shots"].append({"stem": stem, "files": [str(path) for path in files]})
        if not args.no_save:
            try:
                call(
                    args.url,
                    args.token,
                    args.timeout,
                    "save_place",
                    studio_id=studio_id,
                )
            except MCPError:
                # Some Studio builds advertise save_place without a studio_id field.
                call(args.url, args.token, args.timeout, "save_place")
            report["save"] = "ok"
            report["verify"] = text_of(
                args.url,
                args.token,
                args.timeout,
                PREVIEW_VERIFY_CODE,
                studio_id,
                datamodel="Edit",
            )
            if report["verify"].startswith("static=MISSING") or "hidden=false" not in report["verify"]:
                raise MCPError("save verification failed: " + report["verify"])
        console = result_text(
            call(args.url, args.token, args.timeout, "get_console_output", studio_id=studio_id)
        )
        report["console"] = console[-4000:]
        report["console_errors"] = [
            line
            for line in console.splitlines()
            if any(word in line.lower() for word in ERROR_WORDS)
        ]
    except (MCPError, OSError, ValueError) as exc:
        report["error"] = str(exc)
        # A failed require prints the real error in Studio's Output window. Read it so the
        # next step does not depend on a screenshot of the panel.
        if report["studio_id"]:
            try:
                console = result_text(
                    call(
                        args.url,
                        args.token,
                        args.timeout,
                        "get_console_output",
                        studio_id=report["studio_id"],
                    )
                )
                report["console"] = console[-4000:]
            except (MCPError, OSError, ValueError):
                pass

    report["ok"] = (
        bool(report["shots"])
        and not report["error"]
        and (args.no_save or report["save"] == "ok")
    )
    report_path = out_dir / "preview-report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for entry in report["shots"]:
        for path in entry["files"]:
            print(path)
    print(f"bridge-preview: {len(report['shots'])} shot(s), report -> {report_path}")
    if report["build"]:
        print(f"  build: {report['build']}")
    if report["save"]:
        print(f"  save: {report['save']}  verify: {report['verify']}")
    if report["error"]:
        print(f"  error: {report['error']}", file=sys.stderr)
        if report.get("console"):
            print("  console tail:", file=sys.stderr)
            for line in report["console"].splitlines()[-12:]:
                print("    " + line, file=sys.stderr)
        return EXIT_BACKEND
    return EXIT_PASS if report["ok"] else EXIT_BACKEND


def _has_video_trigger(props: dict[str, Any]) -> bool:
    for key, spec in props.items():
        low = key.lower()
        kind = str((spec or {}).get("type", ""))
        if kind == "boolean" and ("video" in low or "record" in low):
            return True
        if kind in ("number", "integer") and any(
            word in low for word in ("video", "duration", "seconds")
        ):
            return True
        enum = (spec or {}).get("enum")
        if isinstance(enum, list) and any("video" in str(value).lower() for value in enum):
            return True
    return False


def pick_clip_tool(
    tools: list[dict[str, Any]], wanted: str
) -> tuple[str, dict[str, Any]]:
    by_name = {str(tool.get("name", "")): tool for tool in tools}
    if wanted:
        tool = by_name.get(wanted)
        return wanted, (tool.get("inputSchema") if tool else {}) or {}
    for name in ("screen_capture", "video_capture"):
        tool = by_name.get(name)
        if not tool:
            continue
        props = (tool.get("inputSchema") or {}).get("properties") or {}
        if name == "video_capture" or _has_video_trigger(props):
            return name, tool.get("inputSchema") or {}
    tool = by_name.get("screen_capture", {})
    return "screen_capture", (tool.get("inputSchema") if tool else {}) or {}


def parse_override(text: str) -> tuple[str, Any]:
    key, separator, raw = text.partition("=")
    if not separator or not key.strip():
        raise ValueError(f"--arg needs key=value, got {text!r}")
    low = raw.lower()
    value: Any = raw
    if low in ("true", "false"):
        value = low == "true"
    else:
        try:
            value = int(raw)
        except ValueError:
            try:
                value = float(raw)
            except ValueError:
                value = raw
    return key.strip(), value


def build_clip_arguments(
    schema: dict[str, Any], seconds: float, fps: int, overrides: dict[str, Any]
) -> tuple[dict[str, Any], list[str]]:
    """Fill only the argument names this Studio build actually advertises."""
    props = schema.get("properties") or {}
    arguments: dict[str, Any] = {}
    used: list[str] = []
    if "capture_id" in props:
        arguments["capture_id"] = f"Clip_{int(time.time())}"
    for key, spec in props.items():
        low = key.lower()
        spec = spec if isinstance(spec, dict) else {}
        kind = str(spec.get("type", ""))
        enum = spec.get("enum")
        if kind == "boolean" and ("video" in low or "record" in low):
            arguments[key] = True
            used.append(key)
        elif kind in ("number", "integer") and any(
            word in low for word in ("duration", "seconds", "length")
        ):
            arguments[key] = seconds
            used.append(key)
        elif kind in ("number", "integer") and any(
            word in low for word in ("fps", "frame_rate", "framerate")
        ):
            arguments[key] = fps
            used.append(key)
        elif kind == "string" and any(
            word in low for word in ("format", "codec", "extension")
        ):
            arguments[key] = "mp4"
            used.append(key)
        elif isinstance(enum, list) and any("video" in str(value).lower() for value in enum):
            arguments[key] = next(
                str(value) for value in enum if "video" in str(value).lower()
            )
            used.append(key)
    arguments.update(overrides)
    used.extend(overrides)
    return arguments, used


def click_play(args: argparse.Namespace, studio_id: str) -> str:
    """Read the Play button rectangle and click its centre on the client."""
    location = parse_xy(
        text_of(args.url, args.token, args.timeout, PLAY_BUTTON_CODE, studio_id)
    )
    if location is None:
        return "skipped: the Play button was not found in PlayerGui"
    x, y = location
    # Studio's user_mouse_input takes moveTo/mouseButtonClick, not move/click. The
    # instance_path form also works, but the viewport point is what the shot shows.
    call(
        args.url,
        args.token,
        args.timeout,
        "user_mouse_input",
        actions=[
            {"action": "moveTo", "x": x, "y": y},
            {"action": "mouseButtonClick", "mouse_button": "left"},
        ],
        datamodel_type="Client",
        studio_id=studio_id,
    )
    return f"clicked Play at {x},{y}"


def video_arguments(
    schema: dict[str, Any], studio_id: str, overrides: dict[str, Any]
) -> dict[str, Any]:
    """Arguments for the start/stop video_capture tool, when the build has one."""
    props = schema.get("properties") or {}
    arguments: dict[str, Any] = {"studio_id": studio_id}
    if "is_start" in props:
        arguments["is_start"] = True
    enum = (props.get("datamodel_type") or {}).get("enum") or []
    if enum:
        arguments["datamodel_type"] = "Client" if "Client" in enum else enum[0]
    arguments.update(overrides)
    return arguments


def run_clip(args: argparse.Namespace) -> int:
    """Record a short playtest clip through Studio's screen_capture."""
    if missing_target(args):
        return EXIT_BACKEND
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {
        "ok": False,
        "bridge": args.url,
        "studio_id": None,
        "tool": None,
        "schema_keys": [],
        "arguments": {},
        "click": None,
        "files": [],
        "console_errors": [],
        "error": None,
    }
    studio_id = args.studio_id
    started = False
    try:
        if not studio_id:
            studios = studios_from_result(
                call(args.url, args.token, args.timeout, "list_roblox_studios")
            )
            rows = [row for row in studios if studio_id_of(row)]
            if not rows:
                raise MCPError("no Studio is connected to the bridge")
            if args.studio:
                wanted = args.studio.lower()
                rows = [
                    row
                    for row in rows
                    if wanted
                    in " ".join(
                        str(row.get(key, "")) for key in ("name", "id", "studio_id")
                    ).lower()
                ]
                if not rows:
                    raise MCPError(f"no connected Studio matches {args.studio!r}")
            studio_id = studio_id_of(rows[0])
        report["studio_id"] = studio_id

        listing = rpc(args.url, args.token, "tools/list", {}, args.timeout)
        tool_name, schema = pick_clip_tool(listing.get("tools") or [], args.tool)
        props = schema.get("properties") or {}
        report["tool"] = tool_name
        report["schema_keys"] = sorted(props)
        overrides: dict[str, Any] = {}
        for text in args.arg or []:
            key, value = parse_override(text)
            overrides[key] = value
        recording = tool_name == "video_capture" and "is_start" in props
        if recording:
            arguments = video_arguments(schema, studio_id, overrides)
            report["arguments"] = arguments
        else:
            arguments, used = build_clip_arguments(
                schema, args.seconds, args.fps, overrides
            )
            report["arguments"] = arguments
            if not used:
                raise MCPError(
                    f"no video argument found in the {tool_name} schema. Keys: "
                    + (", ".join(sorted(props)) or "none")
                    + ". Pass --arg key=value to set one."
                )

        if recording and not args.play:
            raise MCPError("video_capture needs Play mode; add --play")

        if args.play:
            call(
                args.url,
                args.token,
                args.timeout,
                "start_stop_play",
                is_start=True,
                studio_id=studio_id,
            )
            started = True
            time.sleep(args.settle)
            # The start screen is gone after the click, so the click must happen inside the
            # recording, not before it. Otherwise the clip is only post-click HUD footage.
            if args.click_play and not recording:
                report["click"] = click_play(args, studio_id)
                time.sleep(args.gap)

        if recording:
            call(
                args.url,
                args.token,
                args.timeout,
                tool_name,
                **{**arguments, "is_start": True},
            )
            pre_roll = min(2.5, max(0.5, args.seconds * 0.4)) if args.click_play else args.seconds
            report["pre_roll"] = pre_roll
            time.sleep(pre_roll)
            if args.click_play:
                report["click"] = click_play(args, studio_id)
                time.sleep(max(0.0, args.seconds - pre_roll))
            result = call(
                args.url,
                args.token,
                args.timeout,
                tool_name,
                **{**arguments, "is_start": False},
            )
        else:
            result = call(args.url, args.token, args.timeout, tool_name, **arguments)
        files = save_media(result, out_dir, "clip")
        report["files"] = [str(path) for path in files]
        if not files:
            raise MCPError(
                "the tool returned no media: " + (result_text(result)[:300] or "empty result")
            )
        console = result_text(
            call(args.url, args.token, args.timeout, "get_console_output", studio_id=studio_id)
        )
        report["console"] = console[-4000:]
        report["console_errors"] = [
            line
            for line in console.splitlines()
            if any(word in line.lower() for word in ERROR_WORDS)
        ]
    except (MCPError, OSError, ValueError) as exc:
        report["error"] = str(exc)
    finally:
        if started and not args.keep_playing:
            try:
                call(
                    args.url,
                    args.token,
                    args.timeout,
                    "start_stop_play",
                    is_start=False,
                    studio_id=studio_id,
                )
            except (MCPError, OSError):
                pass

    report["ok"] = bool(report["files"]) and not report["error"]
    report_path = out_dir / "clip-report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for path in report["files"]:
        print(path)
    print(f"bridge-clip: {len(report['files'])} file(s), report -> {report_path}")
    if report["error"]:
        print(f"  error: {report['error']}", file=sys.stderr)
        return EXIT_BACKEND
    if report["console_errors"]:
        print(
            f"  {len(report['console_errors'])} console error line(s); see the report",
            file=sys.stderr,
        )
        return EXIT_CONSOLE
    return EXIT_PASS if report["ok"] else EXIT_BACKEND


# --------------------------------------------------------------------------- CLI
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mcp_http_bridge",
        description="Serve Studio's MCP tools over HTTP, or capture screenshots through it.",
    )
    sub = parser.add_subparsers(dest="mode", required=True)

    serve = sub.add_parser("serve", help="run beside Studio and forward its stdio MCP server")
    serve.add_argument("--host", default="127.0.0.1", help="bind address (default 127.0.0.1)")
    serve.add_argument("--port", type=int, default=8787)
    serve.add_argument(
        "--token",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", ""),
        help="shared secret; defaults to ROBLOX_MCP_BRIDGE_TOKEN and is required",
    )
    serve.add_argument(
        "--mcp-cmd",
        default="",
        help=f"Studio MCP launcher (default: {DEFAULT_MCP.replace('%', '%%')})",
    )
    serve.add_argument("--timeout", type=float, default=600.0, help="per-call timeout in seconds")
    serve.add_argument("--studio", default="", help="Studio name or id this window shows")
    serve.add_argument("--place-id", default="", help="label the window when Studio does not")
    serve.add_argument("--universe-id", default="", help="label the window when Studio does not")
    serve.add_argument("--name", default="", help="label the window when Studio does not")

    check = sub.add_parser("check", help="verify a running bridge and list its Studio")
    check.add_argument(
        "--url",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_URL", ""),
        help="bridge base URL; defaults to ROBLOX_MCP_BRIDGE_URL",
    )
    check.add_argument(
        "--token",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", ""),
        help="shared secret; defaults to ROBLOX_MCP_BRIDGE_TOKEN",
    )
    check.add_argument("--timeout", type=float, default=60.0, help="per-call timeout in seconds")

    capture = sub.add_parser("capture", help="call screen_capture through a running bridge")
    capture.add_argument(
        "--url",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_URL", ""),
        help="bridge base URL; defaults to ROBLOX_MCP_BRIDGE_URL",
    )
    capture.add_argument(
        "--token",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", ""),
        help="shared secret; defaults to ROBLOX_MCP_BRIDGE_TOKEN",
    )
    capture.add_argument("--out", default="captures/bridge", help="where the PNGs are written")
    capture.add_argument("--studio", default="", help="Studio name substring to select")
    capture.add_argument("--studio-id", default="", help="exact Studio instance id")
    capture.add_argument(
        "--play", action="store_true", help="start a playtest first (a start screen needs this)"
    )
    capture.add_argument(
        "--click-play", action="store_true", help="click the on-screen Play button, then capture the HUD"
    )
    capture.add_argument("--settle", type=float, default=8.0, help="seconds to wait after Play starts")
    capture.add_argument("--gap", type=float, default=1.2, help="seconds between shots")
    capture.add_argument("--timeout", type=float, default=180.0, help="per-call timeout in seconds")
    capture.add_argument("--keep-playing", action="store_true", help="leave the playtest running")

    look = sub.add_parser("look", help="take N viewport shots through a running bridge")
    look.add_argument(
        "--url",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_URL", ""),
        help="bridge base URL; defaults to ROBLOX_MCP_BRIDGE_URL",
    )
    look.add_argument(
        "--token",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", ""),
        help="shared secret; defaults to ROBLOX_MCP_BRIDGE_TOKEN",
    )
    look.add_argument("--out", default="captures/look", help="where the PNGs are written")
    look.add_argument("--studio", default="", help="Studio name substring to select")
    look.add_argument("--studio-id", default="", help="exact Studio instance id")
    look.add_argument("--play", action="store_true", help="start a playtest first")
    look.add_argument("--shots", type=int, default=3, help="number of shots (1-12)")
    look.add_argument("--settle", type=float, default=8.0, help="seconds to wait after Play starts")
    look.add_argument("--gap", type=float, default=2.0, help="seconds between shots")
    look.add_argument("--timeout", type=float, default=180.0, help="per-call timeout in seconds")
    look.add_argument("--keep-playing", action="store_true", help="leave the playtest running")

    preview = sub.add_parser(
        "preview", help="build the world in Edit, capture it, and save the place"
    )
    preview.add_argument(
        "--url",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_URL", ""),
        help="bridge base URL; defaults to ROBLOX_MCP_BRIDGE_URL",
    )
    preview.add_argument(
        "--token",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", ""),
        help="shared secret; defaults to ROBLOX_MCP_BRIDGE_TOKEN",
    )
    preview.add_argument("--out", default="captures/preview", help="where the PNGs are written")
    preview.add_argument("--studio", default="", help="Studio name substring to select")
    preview.add_argument("--studio-id", default="", help="exact Studio instance id")
    preview.add_argument(
        "--no-save", action="store_true", help="build and capture only; do not save the place"
    )
    preview.add_argument("--settle", type=float, default=4.0, help="seconds after Play stops")
    preview.add_argument("--gap", type=float, default=1.5, help="seconds before each shot")
    preview.add_argument("--timeout", type=float, default=600.0, help="per-call timeout in seconds")

    clip = sub.add_parser("clip", help="record a short playtest clip through screen_capture")
    clip.add_argument(
        "--url",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_URL", ""),
        help="bridge base URL; defaults to ROBLOX_MCP_BRIDGE_URL",
    )
    clip.add_argument(
        "--token",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", ""),
        help="shared secret; defaults to ROBLOX_MCP_BRIDGE_TOKEN",
    )
    clip.add_argument("--out", default="captures/clip", help="where the clip is written")
    clip.add_argument("--studio", default="", help="Studio name substring to select")
    clip.add_argument("--studio-id", default="", help="exact Studio instance id")
    clip.add_argument("--play", action="store_true", help="start a playtest first")
    clip.add_argument(
        "--click-play",
        action="store_true",
        help="click the on-screen Play button before recording",
    )
    clip.add_argument("--seconds", type=float, default=6.0, help="clip length in seconds")
    clip.add_argument("--fps", type=int, default=30, help="frame rate")
    clip.add_argument("--tool", default="", help="force a tool name instead of screen_capture")
    clip.add_argument(
        "--arg",
        action="append",
        default=[],
        metavar="KEY=VALUE",
        help="extra tool argument, for example --arg record_video=true",
    )
    clip.add_argument("--settle", type=float, default=8.0, help="seconds to wait after Play starts")
    clip.add_argument("--gap", type=float, default=1.2, help="seconds to wait after the Play click")
    clip.add_argument("--timeout", type=float, default=180.0, help="per-call timeout in seconds")
    clip.add_argument("--keep-playing", action="store_true", help="leave the playtest running")

    sessions = sub.add_parser("sessions", help="list the Studio windows that answer now")
    sessions.add_argument(
        "--url",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_URL", ""),
        help="hub or bridge base URL; defaults to ROBLOX_MCP_BRIDGE_URL",
    )
    sessions.add_argument(
        "--token",
        default=os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", ""),
        help="shared secret; defaults to ROBLOX_MCP_BRIDGE_TOKEN",
    )
    sessions.add_argument("--json", action="store_true", help="print JSON instead of a table")

    # Every call can name the window it wants. One target is enough for any number of windows.
    for mode in ("check", "capture", "look", "preview", "clip"):
        sub.choices[mode].add_argument(
            "--target",
            default="",
            help="place id, universe id, port or name of the Studio window to use",
        )
    return parser


def run_sessions(args: argparse.Namespace) -> int:
    """Delegate to the session listing in studio_hub, so there is one format."""
    import studio_hub

    argv = ["sessions", "--url", args.url, "--token", args.token or ""]
    if getattr(args, "json", False):
        argv.append("--json")
    return studio_hub.main(argv)


def resolve_url(args: argparse.Namespace) -> int | None:
    """Fill in --url from the local registry when only --target was given."""
    if args.url or not _TARGET:
        return None
    try:
        import studio_hub

        row = studio_hub.resolve(_TARGET)
    except ImportError as exc:
        print(f"cannot load studio_hub: {exc}", file=sys.stderr)
        return EXIT_BACKEND
    except Exception as exc:  # HubError carries the session list already
        print(str(exc), file=sys.stderr)
        return EXIT_BACKEND
    args.url = studio_hub.local_url(row)
    print(f"target {_TARGET}: {args.url}", file=sys.stderr)
    return None


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    set_target(getattr(args, "target", ""))
    if args.mode == "sessions":
        return run_sessions(args)
    if args.mode != "serve":
        failed = resolve_url(args)
        if failed is not None:
            return failed
    if args.mode == "serve":
        return run_serve(args)
    if args.mode == "check":
        return run_check(args)
    if args.mode == "look":
        return run_look(args)
    if args.mode == "preview":
        return run_preview(args)
    if args.mode == "clip":
        return run_clip(args)
    return run_capture(args)


if __name__ == "__main__":
    raise SystemExit(main())
