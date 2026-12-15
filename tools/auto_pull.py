#!/usr/bin/env python3
"""Watch `origin/main` and make the open BETA Studio place match it through the local bridge.

Run on the PC that has the bridge and Studio open:

    py -3 tools\\auto_pull.py            # watch; check every 20 s
    py -3 tools\\auto_pull.py --once     # one pass and exit

Every 20 s it runs `git fetch -q origin`. When `origin/main` moves, it reads every
`projects/hidden-gems-beta/src/**/*.luau` straight from `origin/main` (no pull, no checkout),
compares the hash with the place script, creates a missing leaf when needed, and writes only
the scripts whose hash differs. It uses the local bridge at http://127.0.0.1:8787 and the token
from `captures/bridge-secrets.txt`. It never prints the token.

It never saves, never publishes and never deletes. Read-only scripts are skipped. If the open
place version is older than the newest known version, it prints one loud warning and pushes
nothing. If the bridge is silent, it waits and retries quietly.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import deploy  # noqa: E402

BRIDGE_URL = "http://127.0.0.1:8787"
SECRETS = ROOT / "captures" / "bridge-secrets.txt"
SRC_PREFIX = "projects/hidden-gems-beta/src/"
POLL_SECONDS = 20.0
READ_ONLY = (
    "HudLayout",
    "HudButtons",
    "HudClient",
    "VillageSnipeHud",
    "Shop",
    "Outfitters",
    "FieldBag",
    "HudNotices",
    "BagClient",
    "Config",
    "Guidance",
)
_READ_ONLY_LOWER = frozenset(name.lower() for name in READ_ONLY)
NEW_LEAF_TYPES = {
    "StarterPlayer.StarterPlayerScripts.BetaClient.SprintBar": "LocalScript",
    "StarterPlayer.StarterPlayerScripts.BetaClient.SprintStamina": "ModuleScript",
}


class AutoPullError(Exception):
    """A local setup fault, such as a missing secrets file."""


class BridgeSilent(Exception):
    """The local bridge did not answer; the watcher will retry quietly."""


def read_token(path: Path = SECRETS) -> str:
    """Read ROBLOX_MCP_BRIDGE_TOKEN from the secrets file without ever printing it."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise AutoPullError(f"cannot read {path}: {exc.strerror or 'read failed'}") from None
    for raw in text.splitlines():
        line = raw.strip().lstrip("\ufeff")
        key, sep, value = line.partition("=")
        if sep and key.strip() == "ROBLOX_MCP_BRIDGE_TOKEN":
            token = value.strip().strip('"').strip("'")
            if token:
                return token
    raise AutoPullError(f"no ROBLOX_MCP_BRIDGE_TOKEN line in {path}")


def place_path_for(repo_path: str) -> str | None:
    """Map a repo path to its Studio path using deploy.py's folder map, or None."""
    rel = repo_path.replace("\\", "/")
    if rel.startswith("./"):
        rel = rel[2:]
    if rel.startswith(SRC_PREFIX):
        rel = rel[len(SRC_PREFIX):]
    elif rel.startswith("src/"):
        rel = rel[4:]
    parts = [part for part in rel.split("/") if part]
    if len(parts) < 2 or not parts[-1].endswith(".luau"):
        return None
    place_root = dict(deploy.FOLDERS).get(parts[0])
    if place_root is None:
        return None
    leaf = ".".join(parts[1:])
    return place_root + "." + leaf[:-len(".luau")]


def is_read_only(repo_path: str) -> bool:
    """True when the file is on the read-only skip list."""
    return Path(repo_path.replace("\\", "/")).stem.lower() in _READ_ONLY_LOWER


def _hash_text(text: str) -> str:
    return deploy.sha(text.rstrip("\n"))


def changed_files(
    entries: list[tuple[str, str, str]],
    place_sources: dict[str, str | None],
) -> tuple[list[tuple[str, str, str]], list[tuple[str, str]]]:
    """Return (to_push, skipped_read_only) from (repo path, place path, source) rows."""
    to_push: list[tuple[str, str, str]] = []
    skipped: list[tuple[str, str]] = []
    for repo_path, place_path, source in entries:
        if is_read_only(repo_path):
            skipped.append((repo_path, place_path))
            continue
        place_source = place_sources.get(place_path)
        if place_source is None or _hash_text(place_source) != _hash_text(source):
            to_push.append((repo_path, place_path, source))
    return to_push, skipped


def leaf_class(place_path: str, source: str) -> str:
    """Pick the Roblox class for a missing leaf."""
    if place_path in NEW_LEAF_TYPES:
        return NEW_LEAF_TYPES[place_path]
    if re.search(r"(?m)^return\b", source):
        return "ModuleScript"
    return "LocalScript" if place_path.startswith("StarterPlayer.") else "ModuleScript"


def _lua_string(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def ensure_leaf_code(place_path: str, source: str) -> str:
    """Luau code that creates one missing leaf, named and parented, and nothing else."""
    segments = place_path.split(".")
    if len(segments) < 2:
        raise AutoPullError(f"bad place path: {place_path}")
    leaf = segments[-1]
    parents = segments[1:-1]
    lines = [f"local n0 = game:GetService({_lua_string(segments[0])})"]
    for index, segment in enumerate(parents, start=1):
        lines.append(
            f"local n{index} = n{index - 1} and n{index - 1}:FindFirstChild({_lua_string(segment)}, true)"
        )
    parent = f"n{len(parents)}"
    lines.extend([
        f"if not {parent} then return {_lua_string('MISSING-PARENT ' + place_path)} end",
        f"local existing = {parent}:FindFirstChild({_lua_string(leaf)}, true)",
        'if existing then return "EXISTS " .. existing.ClassName end',
        f"local s = Instance.new({_lua_string(leaf_class(place_path, source))})",
        f"s.Name = {_lua_string(leaf)}",
        f"s.Parent = {parent}",
        'return "CREATED " .. s:GetFullName()',
    ])
    return "\n".join(lines) + "\n"


def newest_known_version(root: Path = ROOT) -> int:
    """Highest BETA version recorded in the local repo's SAVE-LOCK and SAVE-ACKS files."""
    best = 0
    for rel in ("SAVE-LOCK.md", "docs/SAVE-ACKS.md"):
        path = root / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for pattern in (r"\bv(\d+)\b", r"\bversion\s+(\d+)\b"):
            for match in re.finditer(pattern, text, flags=re.IGNORECASE):
                best = max(best, int(match.group(1)))
    return best


def _git_bytes(root: Path, args: list[str]) -> subprocess.CompletedProcess[bytes] | None:
    try:
        return subprocess.run(
            ["git", *args],
            cwd=str(root),
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    except OSError:
        return None


def git_fetch(root: Path = ROOT) -> bool:
    """Quiet `git fetch origin`; True on success."""
    try:
        result = subprocess.run(
            ["git", "fetch", "-q", "origin"],
            cwd=str(root),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    except OSError:
        return False
    return result.returncode == 0


def origin_rev(root: Path = ROOT) -> str | None:
    result = _git_bytes(root, ["rev-parse", "--verify", "origin/main"])
    if result is None or result.returncode != 0:
        return None
    rev = result.stdout.decode("utf-8", "replace").strip()
    return rev or None


def origin_files(root: Path = ROOT) -> list[tuple[str, str]]:
    """Every mapped src file on origin/main, from git's tree, not the working folder."""
    result = _git_bytes(root, ["ls-tree", "-r", "--name-only", "origin/main", "--", "projects/hidden-gems-beta/src"])
    if result is None or result.returncode != 0:
        raise AutoPullError("cannot list origin/main")
    out: list[tuple[str, str]] = []
    for line in result.stdout.decode("utf-8", "replace").splitlines():
        repo_path = line.strip()
        place_path = place_path_for(repo_path)
        if place_path is not None:
            out.append((repo_path, place_path))
    return out


def origin_source(root: Path, repo_path: str) -> str:
    result = _git_bytes(root, ["show", f"origin/main:{repo_path}"])
    if result is None or result.returncode != 0:
        raise AutoPullError(f"cannot read origin/main:{repo_path}")
    return result.stdout.decode("utf-8")


class LocalBridge:
    """The local HTTP bridge, using deploy.py's calls with the URL and token fixed locally."""

    def __init__(self, token: str, url: str = BRIDGE_URL):
        self.url = url
        self.token = token
        self.studio_id = ""
        os.environ["ROBLOX_MCP_BRIDGE_URL"] = url
        os.environ["ROBLOX_MCP_BRIDGE_TOKEN"] = token

    def _prepare(self) -> None:
        if self.studio_id:
            return
        try:
            from playtest.mcp_http_bridge import call as raw_call, studios_from_result, studio_id_of
            result = raw_call(self.url, self.token, 30.0, "list_roblox_studios")
            rows = studios_from_result(result)
            studio_id = studio_id_of(rows[0]) if rows else ""
        except Exception as exc:  # noqa: BLE001 - a silent bridge is retried politely
            raise BridgeSilent(str(exc)) from None
        if not studio_id:
            raise BridgeSilent("no Studio is connected")
        self.studio_id = studio_id
        deploy.SID = studio_id

    def _silent(self, exc: Exception):
        self.studio_id = ""
        return BridgeSilent(str(exc))

    def luau(self, code: str, datamodel: str = "Edit", timeout: float = 180.0) -> str:
        self._prepare()
        try:
            return deploy.luau(code, datamodel, timeout)
        except Exception as exc:  # noqa: BLE001
            raise self._silent(exc) from None

    def place_version(self) -> int:
        answer = self.luau("return tostring(game.PlaceVersion)", "Edit", 60.0)
        match = re.search(r"\d+", answer or "")
        if not match:
            raise BridgeSilent("place version missing")
        return int(match.group(0))

    def sources(self, place_paths: list[str]) -> dict[str, str | None]:
        self._prepare()
        try:
            return deploy.place_sources(place_paths)
        except Exception as exc:  # noqa: BLE001
            raise self._silent(exc) from None

    def ensure_leaf(self, place_path: str, source: str) -> str:
        return self.luau(ensure_leaf_code(place_path, source), "Edit", 120.0).strip()

    def push(self, place_path: str, source: str) -> str:
        self._prepare()
        try:
            return deploy.push_one(place_path, source)
        except Exception as exc:  # noqa: BLE001
            raise self._silent(exc) from None


class AutoPuller:
    def __init__(self, root: Path = ROOT, bridge: LocalBridge | None = None, out=print):
        self.root = root
        self.bridge = bridge or LocalBridge(read_token(root / "captures" / "bridge-secrets.txt"))
        self.out = out
        self.newest_version = newest_known_version(root)
        self.last_rev: str | None = None
        self.blocked_rev: str | None = None

    def fetch_rev(self) -> str | None:
        if not git_fetch(self.root):
            return None
        return origin_rev(self.root)

    def sync(self, rev: str, announce_stale: bool = True) -> str:
        """One reconcile pass. Returns ok, stale, silent or failed."""
        try:
            open_version = self.bridge.place_version()
        except BridgeSilent:
            return "silent"
        if open_version < self.newest_version:
            if announce_stale:
                self.out(
                    f"!!! WARNING: open place version {open_version} is older than newest known "
                    f"{self.newest_version} - STOPPING pushes. Open the latest BETA place."
                )
            return "stale"
        self.newest_version = open_version

        try:
            entries: list[tuple[str, str, str]] = []
            candidates: list[str] = []
            for repo_path, place_path in origin_files(self.root):
                if is_read_only(repo_path):
                    entries.append((repo_path, place_path, ""))
                    continue
                entries.append((repo_path, place_path, origin_source(self.root, repo_path)))
                candidates.append(place_path)
            sources = self.bridge.sources(candidates) if candidates else {}
        except (AutoPullError, BridgeSilent):
            return "silent"

        to_push, _skipped = changed_files(entries, sources)
        self.out("read-only skipped: " + ", ".join(READ_ONLY))
        if not to_push:
            self.out(f"auto-pull: {rev[:7]} is already in the place")
            return "ok"
        for repo_path, place_path, source in to_push:
            if sources.get(place_path) is None:
                try:
                    made = self.bridge.ensure_leaf(place_path, source)
                except BridgeSilent:
                    return "silent"
                if not made.startswith(("CREATED ", "EXISTS ")):
                    self.out(f"auto-pull: skip {repo_path}: {made[:120]}")
                    return "failed"
            try:
                answer = self.bridge.push(place_path, source)
            except BridgeSilent:
                return "silent"
            if not answer.startswith("OK"):
                self.out(f"auto-pull: fail {repo_path}: {answer[:120]}")
                return "failed"
            self.out(f"auto-pull: pushed {repo_path} -> {place_path}")
        self.out(f"auto-pull: {rev[:7]} landed, {len(to_push)} file(s)")
        return "ok"


def run(puller: AutoPuller, once: bool = False, interval: float = POLL_SECONDS, sleep=time.sleep) -> int:
    while True:
        rev = puller.fetch_rev()
        if rev is not None:
            should = once or rev != puller.last_rev or puller.blocked_rev == rev
            if should:
                status = puller.sync(rev, announce_stale=puller.blocked_rev != rev)
                if status == "ok":
                    puller.last_rev = rev
                    puller.blocked_rev = None
                elif status == "stale":
                    puller.blocked_rev = rev
                elif status == "failed":
                    puller.last_rev = None
        if once:
            return 0 if rev is not None and puller.last_rev == rev else 1
        sleep(interval)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Push origin/main BETA src changes through the local Studio bridge.")
    parser.add_argument("--once", action="store_true", help="run one pass and exit")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        token = read_token(SECRETS)
    except AutoPullError as error:
        print(f"auto-pull: {error}")
        return 2
    puller = AutoPuller(bridge=LocalBridge(token))
    if not args.once:
        print("auto-pull: watching origin/main every 20 s through http://127.0.0.1:8787 (Ctrl+C to stop)")
    try:
        return run(puller, once=args.once)
    except KeyboardInterrupt:
        print("auto-pull: stopped")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
