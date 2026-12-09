#!/usr/bin/env python3
"""Start the Studio capture bridge and a public tunnel with one command.

Run this on the Windows PC that has Roblox Studio open, with the place loaded and
Assistant > MCP Servers > "Enable Studio as MCP server" turned on:

    py -3 scripts\\playtest\\start_capture.py

It makes a random token, starts ``mcp_http_bridge.py serve`` on 127.0.0.1, starts
``cloudflared tunnel --url http://127.0.0.1:8787``, waits for the public URL, and writes both
values to ``captures/bridge-secrets.txt``. Put those two values in Freebuff under
Settings > Project settings > Secrets, then the agent can take screenshots itself.

The token is passed to the bridge in its environment, not on its command line. The bridge
stays bound to 127.0.0.1; only the tunnel can reach it. Stop both with Ctrl+C.

To save the Edit preview without a tunnel, run ``start_capture.py --preview`` on the same PC.
It starts the local bridge, builds the world in Edit, captures two shots, calls ``save_place``
and stops. It never publishes.

Exit codes: 0 stopped by the user, 2 setup failed (Python, Studio MCP, cloudflared or the
tunnel). ``--no-tunnel`` skips cloudflared for a local-only check.
"""

from __future__ import annotations

import argparse
import os
import re
import secrets
import shutil
import signal
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path
from queue import Empty, Full, Queue

ROOT = Path(__file__).resolve().parents[2]
BRIDGE = Path(__file__).resolve().parent / "mcp_http_bridge.py"
SECRETS = ROOT / "captures" / "bridge-secrets.txt"
TUNNEL_URL = re.compile(r"https://[a-z0-9-]+\.trycloudflare\.com")


def say(message: str) -> None:
    print(message, flush=True)


def find_cloudflared(explicit: str) -> str | None:
    if explicit:
        return explicit if Path(explicit).is_file() else None
    found = shutil.which("cloudflared")
    if found:
        return found
    local = ROOT / ".tools" / ("cloudflared.exe" if os.name == "nt" else "cloudflared")
    return str(local) if local.is_file() else None


def pump(stream, prefix: str, lines: Queue[str]) -> None:
    """Echo a child process stream and keep recent lines for URL detection."""
    for line in stream:
        text = line.rstrip()
        if not text:
            continue
        try:
            lines.put_nowait(text)
        except Full:
            pass
        say(f"[{prefix}] {text}")


def spawn_flags() -> int:
    """A new process group lets stop() send Ctrl+Break on Windows."""
    return subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0


def wait_for_health(url: str, token: str, proc: subprocess.Popen, timeout: float) -> bool:
    deadline = time.monotonic() + timeout
    request = urllib.request.Request(
        url.rstrip("/") + "/health", headers={"Authorization": f"Bearer {token}"}
    )
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            return False
        try:
            with urllib.request.urlopen(request, timeout=2) as response:
                return response.status == 200
        except (urllib.error.URLError, OSError):
            time.sleep(0.5)
    return False


def stop(proc: subprocess.Popen | None) -> None:
    if proc is None or proc.poll() is not None:
        return
    try:
        if os.name == "nt":
            proc.send_signal(signal.CTRL_BREAK_EVENT)
        else:
            proc.send_signal(signal.SIGINT)
    except (OSError, ValueError):
        proc.terminate()
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()


def existing_token() -> str:
    """Reuse the last token so a restart only changes the public URL."""
    try:
        for line in SECRETS.read_text(encoding="utf-8").splitlines():
            if line.startswith("ROBLOX_MCP_BRIDGE_TOKEN="):
                return line.split("=", 1)[1].strip()
    except OSError:
        pass
    return ""


def run(args: argparse.Namespace) -> int:
    token = args.token or existing_token() or secrets.token_urlsafe(32)
    bridge_cmd = [
        sys.executable,
        "-u",
        str(BRIDGE),
        "serve",
        "--port",
        str(args.port),
        "--timeout",
        "600",
    ]
    if args.mcp_cmd:
        bridge_cmd += ["--mcp-cmd", args.mcp_cmd]
    env = os.environ.copy()
    env["ROBLOX_MCP_BRIDGE_TOKEN"] = token

    say(f"starting the Studio bridge on 127.0.0.1:{args.port}")
    bridge = subprocess.Popen(
        bridge_cmd,
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        creationflags=spawn_flags(),
    )
    assert bridge.stdout is not None
    bridge_lines: Queue[str] = Queue(maxsize=500)
    threading.Thread(
        target=pump, args=(bridge.stdout, "bridge", bridge_lines), daemon=True
    ).start()

    local_url = f"http://127.0.0.1:{args.port}"
    if not wait_for_health(local_url, token, bridge, args.wait):
        say("the bridge did not become healthy. Last lines:")
        while True:
            try:
                say("  " + bridge_lines.get_nowait())
            except Empty:
                break
        stop(bridge)
        say(
            "Check that Studio is open, the place is loaded, and Assistant > MCP Servers > "
            "'Enable Studio as MCP server' is on."
        )
        return 2

    if args.preview:
        say("building the world in Edit, capturing it and saving the place")
        say("This is Ctrl+S on this PC. It does not publish.")
        preview_cmd = [
            sys.executable,
            str(BRIDGE),
            "preview",
            "--out",
            str(ROOT / "captures" / "preview"),
        ]
        preview_env = os.environ.copy()
        preview_env["ROBLOX_MCP_BRIDGE_URL"] = local_url
        preview_env["ROBLOX_MCP_BRIDGE_TOKEN"] = token
        code = subprocess.call(preview_cmd, cwd=str(ROOT), env=preview_env)
        stop(bridge)
        return code

    tunnel: subprocess.Popen | None = None
    public_url = local_url
    if not args.no_tunnel:
        cloudflared = find_cloudflared(args.cloudflared)
        if cloudflared is None:
            stop(bridge)
            say("cloudflared was not found.")
            say("Install it with:  winget install --id Cloudflare.cloudflared")
            return 2
        say("starting the tunnel")
        tunnel = subprocess.Popen(
            [cloudflared, "tunnel", "--url", local_url, "--no-autoupdate"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            creationflags=spawn_flags(),
        )
        assert tunnel.stdout is not None
        tunnel_lines: Queue[str] = Queue(maxsize=500)
        threading.Thread(
            target=pump, args=(tunnel.stdout, "tunnel", tunnel_lines), daemon=True
        ).start()
        deadline = time.monotonic() + args.wait
        while time.monotonic() < deadline and tunnel.poll() is None:
            try:
                line = tunnel_lines.get(timeout=1)
            except Empty:
                continue
            match = TUNNEL_URL.search(line)
            if match:
                public_url = match.group(0)
                break
        if public_url == local_url:
            say("the tunnel did not print a public URL.")
            stop(tunnel)
            stop(bridge)
            return 2

    if args.no_tunnel:
        say("")
        say(f"Local bridge only: {local_url}")
        say("This URL is not reachable from the cloud agent, so no secrets were written.")
        say("Keep this window open; Ctrl+C stops the bridge.")
        say("")
    else:
        SECRETS.parent.mkdir(parents=True, exist_ok=True)
        SECRETS.write_text(
            f"ROBLOX_MCP_BRIDGE_URL={public_url}\nROBLOX_MCP_BRIDGE_TOKEN={token}\n",
            encoding="utf-8",
        )
        try:
            SECRETS.chmod(0o600)
        except OSError:
            pass

        say("")
        say("Capture bridge is ready. Save these two values in Freebuff:")
        say("  Settings > Project settings > Secrets")
        say("")
        say(f"ROBLOX_MCP_BRIDGE_URL={public_url}")
        say(f"ROBLOX_MCP_BRIDGE_TOKEN={token}")
        say("")
        say(f"They are also in {SECRETS.relative_to(ROOT)} (gitignored).")
        say("Do not paste them into the chat. Keep this window open; Ctrl+C stops both.")
        say("")

    try:
        while bridge.poll() is None and (tunnel is None or tunnel.poll() is None):
            time.sleep(1)
    except KeyboardInterrupt:
        say("stopping")
    finally:
        stop(tunnel)
        stop(bridge)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="start_capture",
        description="Start the Studio MCP bridge and a cloudflared quick tunnel.",
    )
    parser.add_argument("--port", type=int, default=8787)
    parser.add_argument("--token", default="", help="reuse a token instead of making one")
    parser.add_argument("--mcp-cmd", default="", help="override Studio's MCP launcher")
    parser.add_argument("--cloudflared", default="", help="path to cloudflared")
    parser.add_argument("--no-tunnel", action="store_true", help="local bridge only")
    parser.add_argument(
        "--preview",
        action="store_true",
        help="build the world in Edit, capture it and save the place, then stop",
    )
    parser.add_argument("--wait", type=float, default=60.0, help="seconds to wait for startup")
    args = parser.parse_args(argv)
    try:
        return run(args)
    except KeyboardInterrupt:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
