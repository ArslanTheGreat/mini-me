#!/usr/bin/env python3
"""Serve several Roblox Studio windows at once, and pick one by place.

Today each Studio window needs its own bridge: one stdio MCP child (``%LOCALAPPDATA%\\Roblox\\mcp.bat``)
per window, one port, one token. This file adds the missing pieces around ``mcp_http_bridge.py``:

    hub      one local HTTP server (default 8788) that forwards to every bridge port, so ONE
             tunnel URL reaches every open window
    start    launcher for one Studio window: picks a free port, starts a bridge, adds the
             window to the registry, prints the ready line, and keeps the entry fresh
    sessions list the windows that answer right now, with place id and name

The registry is ``captures/studio-sessions.json`` (gitignored). Each row is
``{port, place_id, universe_id, name, last_seen, started}``. The token is shared by every
bridge and lives in the environment or ``captures/bridge-secrets.txt``; it is never in the
registry.

Targeting rule, everywhere: a call names a target (place id, universe id, port or a name
substring). With one window open and no target it goes there. With several open and no target
it refuses and prints the list. It never guesses.

Run it on the PC that has Studio open:

    py -3 scripts/playtest/studio_hub.py hub --tunnel      # once; prints URL + token
    py -3 scripts/playtest/studio_hub.py start             # once per Studio window
    py -3 scripts/playtest/studio_hub.py sessions          # what is open

Exit codes: 0 done, 2 setup or routing problem (the message says which).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import secrets
import signal
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
PLAYTEST_DIR = Path(__file__).resolve().parent
BRIDGE = PLAYTEST_DIR / "mcp_http_bridge.py"
REGISTRY = ROOT / "captures" / "studio-sessions.json"
SECRETS = ROOT / "captures" / "bridge-secrets.txt"
TUNNEL_URL = re.compile(r"https://[a-z0-9-]+\.trycloudflare\.com")
TARGET_HEADER = "X-Studio-Target"
HUB_PORT = 8788
FIRST_PORT = 8787
LAST_PORT = 8846
HEARTBEAT_SECONDS = 15.0
EXIT_PASS = 0
EXIT_BACKEND = 2


class HubError(RuntimeError):
    """A routing or setup step cannot continue."""


# ------------------------------------------------------------------------ registry
def registry_path() -> Path:
    """Where the session list lives. ``STUDIO_REGISTRY`` points elsewhere (tests)."""
    override = os.environ.get("STUDIO_REGISTRY", "").strip()
    return Path(override).expanduser() if override else REGISTRY


def read_registry() -> list[dict[str, Any]]:
    path = registry_path()
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    rows = raw.get("sessions") if isinstance(raw, dict) else raw
    if not isinstance(rows, list):
        return []
    clean: list[dict[str, Any]] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        try:
            port = int(row.get("port") or 0)
        except (TypeError, ValueError):
            continue
        if 0 < port < 65536:
            clean.append({**row, "port": port})
    return clean


def write_registry(rows: list[dict[str, Any]]) -> None:
    path = registry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    body = {"sessions": sorted(rows, key=lambda row: int(row.get("port") or 0))}
    path.write_text(json.dumps(body, indent=2) + "\n", encoding="utf-8")


def upsert(row: dict[str, Any]) -> None:
    rows = [old for old in read_registry() if int(old.get("port") or 0) != int(row["port"])]
    rows.append(row)
    write_registry(rows)


def drop(port: int) -> None:
    write_registry([row for row in read_registry() if int(row.get("port") or 0) != int(port)])


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


# ------------------------------------------------------------------------- secrets
def read_token() -> str:
    """The shared bridge token: environment first, then the secrets file."""
    token = os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", "").strip()
    if token:
        return token
    try:
        for line in SECRETS.read_text(encoding="utf-8").splitlines():
            if line.startswith("ROBLOX_MCP_BRIDGE_TOKEN="):
                return line.split("=", 1)[1].strip()
    except OSError:
        pass
    return ""


def write_secrets(public_url: str, token: str) -> None:
    SECRETS.parent.mkdir(parents=True, exist_ok=True)
    SECRETS.write_text(
        f"ROBLOX_MCP_BRIDGE_URL={public_url}\nROBLOX_MCP_BRIDGE_TOKEN={token}\n",
        encoding="utf-8",
    )
    try:
        SECRETS.chmod(0o600)
    except OSError:
        pass


# ---------------------------------------------------------------------------- HTTP
def http_json(
    url: str,
    token: str,
    timeout: float = 3.0,
    payload: dict[str, Any] | None = None,
    target: str = "",
) -> dict[str, Any]:
    """GET when payload is None, POST otherwise. Adds the target header."""
    headers = {"Authorization": f"Bearer {token}"}
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if target:
        headers[TARGET_HEADER] = target
    request = urllib.request.Request(url, data=data, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read() or b"{}")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:400]
        try:
            body = json.loads(detail)
        except json.JSONDecodeError:
            body = {"error": detail or f"HTTP {exc.code}"}
        raise HubError(str(body.get("error") or detail or f"HTTP {exc.code}")) from exc
    except urllib.error.URLError as exc:
        raise HubError(f"cannot reach {url}: {exc.reason}") from exc


def health(port: int, token: str, timeout: float = 1.0) -> dict[str, Any] | None:
    try:
        body = http_json(f"http://127.0.0.1:{port}/health", token, timeout=timeout)
    except HubError:
        return None
    return body if body.get("ok") else None


def live_sessions(token: str, timeout: float = 1.0) -> list[dict[str, Any]]:
    """Registry rows that answer on their port right now, merged with their own report."""
    live: list[dict[str, Any]] = []
    for row in read_registry():
        report = health(int(row["port"]), token, timeout=timeout)
        if report is None:
            continue
        live.append(
            {
                **row,
                "place_id": str(report.get("place_id") or row.get("place_id") or ""),
                "universe_id": str(report.get("universe_id") or row.get("universe_id") or ""),
                "name": str(report.get("name") or row.get("name") or ""),
                "last_seen": now_iso(),
            }
        )
    return live


# ------------------------------------------------------------------------- routing
def row_values(row: dict[str, Any]) -> list[str]:
    return [
        str(row.get(key) or "")
        for key in ("place_id", "universe_id", "name", "port", "url")
    ]


def matches(row: dict[str, Any], target: str) -> bool:
    wanted = target.strip().lower()
    if not wanted:
        return False
    values = [value.lower() for value in row_values(row) if value]
    return any(wanted == value for value in values)


def partially_matches(row: dict[str, Any], target: str) -> bool:
    wanted = target.strip().lower()
    return bool(wanted) and any(wanted in value.lower() for value in row_values(row) if value)


def table(rows: list[dict[str, Any]]) -> str:
    if not rows:
        return "  (no Studio session is open)"
    lines = []
    for row in rows:
        lines.append(
            "  port={port}  place={place}  universe={universe}  name={name}  last seen {seen}".format(
                port=row.get("port") or "?",
                place=row.get("place_id") or "?",
                universe=row.get("universe_id") or "?",
                name=row.get("name") or "(unnamed)",
                seen=row.get("last_seen") or "?",
            )
        )
    return "\n".join(lines)


def refusal(rows: list[dict[str, Any]], target: str = "") -> HubError:
    """The one message every no-target and no-match case shares."""
    if target:
        head = f'no open Studio session matches target "{target}".'
    else:
        head = f"no target given and {len(rows)} Studio sessions are open."
    tail = "Send a target: the place id, the universe id, the port or part of the name."
    return HubError(f"{head}\n{tail}\n{table(rows)}")


def choose(rows: list[dict[str, Any]], target: str) -> dict[str, Any]:
    """Resolve one row, or raise. Never guesses between two matches."""
    if not rows:
        raise refusal(rows, target)
    if not target:
        if len(rows) == 1:
            return rows[0]
        raise refusal(rows)
    exact = [row for row in rows if matches(row, target)]
    if len(exact) == 1:
        return exact[0]
    if len(exact) > 1:
        raise refusal(exact, target)
    loose = [row for row in rows if partially_matches(row, target)]
    if len(loose) == 1:
        return loose[0]
    raise refusal(loose or rows, target)


def local_url(row: dict[str, Any]) -> str:
    return f"http://127.0.0.1:{int(row['port'])}"


def resolve(target: str, token: str = "") -> dict[str, Any]:
    """Find the bridge for a target from this PC's registry."""
    token = token or read_token()
    rows = live_sessions(token)
    return choose(rows, target)


# ------------------------------------------------------------------- forwarding hub
def make_hub_server(port: int, token: str, host: str = "127.0.0.1") -> ThreadingHTTPServer:
    """The multiplexer: one port, every bridge, routed by target."""

    class HubHandler(BaseHTTPRequestHandler):
        server_version = "StudioHub/1.0"

        def log_message(self, fmt: str, *args: Any) -> None:  # noqa: A003
            sys.stderr.write("hub " + (fmt % args) + "\n")

        def _authorised(self) -> bool:
            header = self.headers.get("Authorization", "")
            bearer = header[7:].strip() if header.lower().startswith("bearer ") else ""
            return bool(bearer) and secrets.compare_digest(bearer, token)

        def _send(self, code: int, payload: dict[str, Any]) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _rows(self) -> list[dict[str, Any]]:
            return live_sessions(token)

        def do_GET(self) -> None:  # noqa: N802
            if not self.path.startswith(("/health", "/sessions")):
                self._send(404, {"error": "use GET /health, GET /sessions or POST /rpc"})
                return
            if not self._authorised():
                self._send(401, {"error": "bad or missing token"})
                return
            rows = self._rows()
            if self.path.startswith("/sessions"):
                self._send(200, {"ok": True, "sessions": rows})
                return
            self._send(200, {"ok": True, "hub": True, "count": len(rows), "sessions": rows})

        def do_POST(self) -> None:  # noqa: N802
            if not self.path.startswith("/rpc"):
                self._send(404, {"error": "use POST /rpc"})
                return
            if not self._authorised():
                self._send(401, {"error": "bad or missing token"})
                return
            length = int(self.headers.get("Content-Length") or 0)
            try:
                message = json.loads(self.rfile.read(length) or b"{}")
            except json.JSONDecodeError:
                self._send(400, {"error": "body is not JSON"})
                return
            target = (self.headers.get(TARGET_HEADER) or str(message.get("target") or "")).strip()
            message.pop("target", None)
            try:
                row = choose(self._rows(), target)
            except HubError as exc:
                self._send(409, {"error": str(exc)})
                return
            try:
                answer = http_json(
                    local_url(row) + "/rpc",
                    token,
                    timeout=640.0,
                    payload=message,
                    target=target,
                )
            except HubError as exc:
                self._send(502, {"error": f"bridge on port {row['port']} failed: {exc}"})
                return
            self._send(200, answer)

    return ThreadingHTTPServer((host, port), HubHandler)


def fetch_sessions(url: str, token: str) -> list[dict[str, Any]]:
    """List sessions behind a hub URL, or a single bridge URL, or the local registry."""
    if url:
        base = url.rstrip("/")
        try:
            body = http_json(base + "/sessions", token, timeout=6.0)
        except HubError:
            body = http_json(base + "/health", token, timeout=6.0)
        rows = body.get("sessions")
        if isinstance(rows, list):
            return [row for row in rows if isinstance(row, dict)]
        if body.get("ok"):
            # One bridge answers directly: it is one session, with no place id on old builds.
            return [{**body, "url": base}]
        return []
    return live_sessions(token)


# ----------------------------------------------------------------------- launcher
def port_is_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            probe.bind(("127.0.0.1", port))
        except OSError:
            return False
    return True


def free_port() -> int:
    # 8788 belongs to the hub, so a window never takes it, even before the hub starts.
    taken = {int(row.get("port") or 0) for row in read_registry()} | {HUB_PORT}
    for port in range(FIRST_PORT, LAST_PORT + 1):
        if port in taken or not port_is_free(port):
            continue
        return port
    raise HubError(
        f"no free port between {FIRST_PORT} and {LAST_PORT}. Close a Studio window and its "
        "launcher window, then try again."
    )


def ready_line(row: dict[str, Any]) -> str:
    return (
        "STUDIO SESSION READY  port={port}  place={place}  universe={universe}  name={name}".format(
            port=row["port"],
            place=row.get("place_id") or "?",
            universe=row.get("universe_id") or "?",
            name=row.get("name") or "(unnamed)",
        )
    )


def run_start(args: argparse.Namespace) -> int:
    token = args.token or read_token()
    if not token:
        print(
            "no bridge token yet. Start the hub first:\n"
            "  py -3 scripts\\playtest\\studio_hub.py hub --tunnel\n"
            "It writes captures\\bridge-secrets.txt, and every window reuses that token.",
            file=sys.stderr,
        )
        return EXIT_BACKEND
    port = args.port or free_port()
    if not port_is_free(port):
        print(f"port {port} is already in use. Leave --port off to pick a free one.", file=sys.stderr)
        return EXIT_BACKEND

    command = [
        sys.executable,
        "-u",
        str(BRIDGE),
        "serve",
        "--port",
        str(port),
        "--timeout",
        "600",
    ]
    if args.mcp_cmd:
        command += ["--mcp-cmd", args.mcp_cmd]
    if args.studio:
        command += ["--studio", args.studio]
    if args.place_id:
        command += ["--place-id", args.place_id]
    if args.universe_id:
        command += ["--universe-id", args.universe_id]
    if args.name:
        command += ["--name", args.name]

    env = os.environ.copy()
    env["ROBLOX_MCP_BRIDGE_TOKEN"] = token
    print(f"starting a bridge for this window on 127.0.0.1:{port}")
    child = subprocess.Popen(command, cwd=str(ROOT), env=env, stdout=sys.stdout, stderr=sys.stderr)

    report = None
    deadline = time.monotonic() + args.wait
    while time.monotonic() < deadline and child.poll() is None:
        report = health(port, token)
        if report is not None:
            break
        time.sleep(0.5)
    if report is None:
        if child.poll() is None:
            child.terminate()
        print(
            "the bridge did not answer. Check that Studio is open on this place and that\n"
            "Assistant > MCP Servers > 'Enable Studio as MCP server' is on.",
            file=sys.stderr,
        )
        return EXIT_BACKEND

    row = {
        "port": port,
        "place_id": str(report.get("place_id") or args.place_id or ""),
        "universe_id": str(report.get("universe_id") or args.universe_id or ""),
        "name": str(report.get("name") or args.name or ""),
        "last_seen": now_iso(),
        "started": now_iso(),
    }
    upsert(row)
    print("")
    print(ready_line(row))
    if not row["place_id"]:
        print("warning: this Studio build did not report a place id. Add --name to label it.")
    print("")
    print("Open sessions now:")
    print(table(live_sessions(token)))
    print("")
    print("Leave this window open. Ctrl+C closes this session.")

    def heartbeat() -> None:
        while child.poll() is None:
            time.sleep(HEARTBEAT_SECONDS)
            if child.poll() is not None:
                return
            fresh = health(port, token)
            if fresh is None:
                continue
            current = {old["port"]: old for old in read_registry()}
            row_now = current.get(port, {**row})
            row_now.update(
                {
                    "place_id": str(fresh.get("place_id") or row_now.get("place_id") or ""),
                    "universe_id": str(
                        fresh.get("universe_id") or row_now.get("universe_id") or ""
                    ),
                    "name": str(fresh.get("name") or row_now.get("name") or ""),
                    "last_seen": now_iso(),
                }
            )
            upsert(row_now)

    threading.Thread(target=heartbeat, name="session-heartbeat", daemon=True).start()
    try:
        while child.poll() is None:
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("stopping")
    finally:
        try:
            if child.poll() is None:
                child.terminate()
                child.wait(timeout=8)
        except (OSError, subprocess.TimeoutExpired):
            try:
                child.kill()
            except OSError:
                pass
        drop(port)
    print(f"session on port {port} closed")
    return EXIT_PASS


# ---------------------------------------------------------------------------- hub
def find_cloudflared(explicit: str) -> str | None:
    import shutil

    if explicit:
        return explicit if Path(explicit).is_file() else None
    found = shutil.which("cloudflared")
    if found:
        return found
    local = ROOT / ".tools" / ("cloudflared.exe" if os.name == "nt" else "cloudflared")
    return str(local) if local.is_file() else None


def run_hub(args: argparse.Namespace) -> int:
    token = args.token or read_token() or secrets.token_urlsafe(32)
    port = args.port or HUB_PORT
    if not port_is_free(port):
        print(f"port {port} is already in use by another program.", file=sys.stderr)
        return EXIT_BACKEND
    server = make_hub_server(port, token, args.host)
    worker = threading.Thread(target=server.serve_forever, name="hub-http", daemon=True)
    worker.start()
    local = f"http://127.0.0.1:{port}"
    print(f"hub: serving every open Studio session on {local}")

    tunnel: subprocess.Popen | None = None
    public_url = local
    if not args.no_tunnel:
        cloudflared = find_cloudflared(args.cloudflared)
        if cloudflared is None:
            server.shutdown()
            print("cloudflared was not found.", file=sys.stderr)
            print("Install it with:  winget install --id Cloudflare.cloudflared", file=sys.stderr)
            return EXIT_BACKEND
        print("hub: starting the tunnel")
        tunnel = subprocess.Popen(
            [cloudflared, "tunnel", "--url", local, "--no-autoupdate"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0,
        )
        assert tunnel.stdout is not None
        deadline = time.monotonic() + args.wait
        for line in tunnel.stdout:
            print("[tunnel] " + line.rstrip())
            match = TUNNEL_URL.search(line)
            if match:
                public_url = match.group(0)
                break
            if tunnel.poll() is not None or time.monotonic() > deadline:
                break
        if public_url == local:
            print("the tunnel did not print a public URL.", file=sys.stderr)
            server.shutdown()
            if tunnel.poll() is None:
                tunnel.terminate()
            return EXIT_BACKEND

    write_secrets(public_url if not args.no_tunnel else "", token)
    print("")
    print("Studio hub is ready. Save these two values in Freebuff:")
    print("  Settings > Project settings > Secrets")
    print("")
    print(f"ROBLOX_MCP_BRIDGE_URL={public_url}")
    print(f"ROBLOX_MCP_BRIDGE_TOKEN={token}")
    print("")
    print(f"They are also in {SECRETS.relative_to(ROOT)} (gitignored).")
    print("Do not paste them into the chat.")
    print("Now open a second window per Studio window:  py -3 scripts\\playtest\\studio_hub.py start")
    print("")

    stop_requested = threading.Event()

    def request_stop(signum: int, frame: Any) -> None:
        stop_requested.set()

    for name in ("SIGTERM", "SIGBREAK"):
        if hasattr(signal, name):
            try:
                signal.signal(getattr(signal, name), request_stop)
            except (OSError, ValueError):
                pass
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
        server.shutdown()
        server.server_close()
        if tunnel is not None and tunnel.poll() is None:
            try:
                tunnel.terminate()
                tunnel.wait(timeout=5)
            except (OSError, subprocess.TimeoutExpired):
                pass
    print("hub: stopped. The public URL is dead until you start it again.")
    return EXIT_PASS


# ------------------------------------------------------------------------- CLI bits
def run_sessions(args: argparse.Namespace) -> int:
    token = args.token or read_token()
    if not token:
        print("no token found. Pass --token or start the hub first.", file=sys.stderr)
        return EXIT_BACKEND
    try:
        rows = fetch_sessions(args.url, token)
    except HubError as exc:
        print(f"sessions failed: {exc}", file=sys.stderr)
        return EXIT_BACKEND
    if args.json:
        print(json.dumps({"sessions": rows}, indent=2))
        return EXIT_PASS
    print(f"{len(rows)} Studio session(s) open:")
    print(table(rows))
    return EXIT_PASS


def run_choose(args: argparse.Namespace) -> int:
    token = args.token or read_token()
    try:
        row = resolve(args.target, token)
    except HubError as exc:
        print(str(exc), file=sys.stderr)
        return EXIT_BACKEND
    print(local_url(row))
    return EXIT_PASS


def run_call(args: argparse.Namespace) -> int:
    token = args.token or read_token()
    try:
        row = resolve(args.target, token)
        body = http_json(
            local_url(row) + "/rpc",
            token,
            timeout=args.timeout,
            payload={
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/call",
                "params": {"name": args.tool, "arguments": json.loads(args.arguments or "{}")},
            },
            target=args.target,
        )
    except HubError as exc:
        print(str(exc), file=sys.stderr)
        return EXIT_BACKEND
    except json.JSONDecodeError as exc:
        print(f"--arguments is not JSON: {exc}", file=sys.stderr)
        return EXIT_BACKEND
    if body.get("error"):
        print(str(body["error"].get("message", body["error"])), file=sys.stderr)
        return EXIT_BACKEND
    for item in (body.get("result") or {}).get("content") or []:
        if isinstance(item, dict) and item.get("type") == "text":
            print(item.get("text", ""))
    return EXIT_PASS


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="studio_hub",
        description="Serve several Roblox Studio windows at once and pick one by place.",
    )
    sub = parser.add_subparsers(dest="mode", required=True)

    def token_arg(p: argparse.ArgumentParser) -> None:
        p.add_argument(
            "--token",
            default=os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", ""),
            help="shared bridge token; defaults to ROBLOX_MCP_BRIDGE_TOKEN or the secrets file",
        )

    start = sub.add_parser("start", help="start a bridge for one Studio window")
    start.add_argument("--port", type=int, default=0, help="fixed port; default is the first free")
    start.add_argument("--studio", default="", help="Studio name or id this window shows")
    start.add_argument("--place-id", default="", help="label the window when Studio does not")
    start.add_argument("--universe-id", default="", help="label the window when Studio does not")
    start.add_argument("--name", default="", help="label the window when Studio does not")
    start.add_argument("--mcp-cmd", default="", help="override Studio's MCP launcher")
    start.add_argument("--wait", type=float, default=90.0, help="seconds to wait for the bridge")
    token_arg(start)

    hub = sub.add_parser("hub", help="run the one-port multiplexer in front of every bridge")
    hub.add_argument("--host", default="127.0.0.1")
    hub.add_argument("--port", type=int, default=HUB_PORT)
    hub.add_argument("--no-tunnel", action="store_true", help="local only, no public URL")
    hub.add_argument("--cloudflared", default="", help="path to cloudflared")
    hub.add_argument("--wait", type=float, default=60.0, help="seconds to wait for the tunnel")
    token_arg(hub)

    sessions = sub.add_parser("sessions", help="list the Studio sessions that answer now")
    sessions.add_argument("--url", default=os.environ.get("ROBLOX_MCP_BRIDGE_URL", ""))
    sessions.add_argument("--json", action="store_true", help="print JSON instead of a table")
    token_arg(sessions)

    choose = sub.add_parser("choose", help="print the local bridge URL for one target")
    choose.add_argument("--target", required=True, help="place id, universe id, port or name")
    token_arg(choose)

    call = sub.add_parser("call", help="send one tool call to one session")
    call.add_argument("--target", required=True, help="place id, universe id, port or name")
    call.add_argument("--tool", required=True)
    call.add_argument("--arguments", default="{}", help="JSON arguments for the tool")
    call.add_argument("--timeout", type=float, default=600.0)
    token_arg(call)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.mode == "start":
            return run_start(args)
        if args.mode == "hub":
            return run_hub(args)
        if args.mode == "sessions":
            return run_sessions(args)
        if args.mode == "choose":
            return run_choose(args)
        return run_call(args)
    except HubError as exc:
        print(str(exc), file=sys.stderr)
        return EXIT_BACKEND
    except KeyboardInterrupt:
        return EXIT_PASS


if __name__ == "__main__":
    raise SystemExit(main())
