#!/usr/bin/env python3
"""List the `src/` folder, push only the named changed files to BETA, and prove the place holds them.

    python3 tools/deploy.py list          # every file and the place path it goes to
    python3 tools/deploy.py push <file>   # push only the named changed file(s), then print what landed
    python3 tools/deploy.py check         # hash each repo file against the place's Source
    python3 tools/deploy.py check --doc   # the same, and write the table to docs/DEPLOY.md

WHY THIS EXISTS
    `tools/beta_push.py` had a hand-written list of 19 files while `src/` holds 114. The other 95 - the floating
    card, the paint, the doors, the air, the crowns - kept running whatever old copy the place was saved with, and
    every save looked clean because no part count ever dropped. This tool has no list: it walks the folder.

    `push` is safe only when it writes the files the build chat changed this pass and nothing else. An empty
    changed list, an unknown name or a substring is refused: a whole-`src` push would write old repo copies over
    newer place work (for example Boofy's v650 HUD repair). See `docs/SAVE-SAFETY.md`.

    `check` is the gate before a save. Every repo file is hashed with sha256 and the place's `Source` is hashed the
    same way; a single row that differs means the place is not the repo, and a save would freeze that difference in.
    Nothing here writes the place except `push`, and nothing here saves.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

from playtest.mcp_http_bridge import call as raw_call, result_text  # noqa: E402

SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
DOC = ROOT / "docs" / "DEPLOY.md"
SID = os.environ.get("ROBLOX_MCP_STUDIO_ID") or "ad08a4a4-b86f-4ad8-9203-de108bdc0a36"

# The one place these tools may write. A local copy opened from a file reports PlaceId 0.
EXPECTED_PLACE_ID = "102583151469622"
EXPECTED_GAME_ID = "10783977372"
ALLOW_NON_BETA = False

# folder in the repo -> folder in the place
FOLDERS = [
    ("shared", "ReplicatedStorage.Shared"),
    ("server", "ServerScriptService.BetaServer"),
    ("client", "StarterPlayer.StarterPlayerScripts.BetaClient"),
    # b8d5b427 (Round 12 source sync) added src/starter/FieldBag.luau and mapped it in
    # default.project.json as StarterPlayer.StarterPlayerScripts.FieldBag.
    ("starter", "StarterPlayer.StarterPlayerScripts"),
]

CHUNK = 8


def bridge_url() -> str:
    """The tunnel address, with a leading 'h' restored: the stored secret says `ttps://`."""
    url = os.environ["ROBLOX_MCP_BRIDGE_URL"]
    return "h" + url if url.startswith("ttps") else url


def call(tool: str, timeout: float = 120.0, **arguments) -> str:
    arguments.setdefault("studio_id", SID)
    return result_text(raw_call(bridge_url(), os.environ["ROBLOX_MCP_BRIDGE_TOKEN"],
                                timeout, tool, **arguments))


def luau(code: str, datamodel: str = "Edit", timeout: float = 180.0) -> str:
    return call("execute_luau", timeout, code=code, datamodel_type=datamodel)


def place_identity() -> tuple[str, str, str]:
    """The open place's ids and name, read through the bridge. '?' means the read failed."""
    code = 'return string.format("%s|%s|%s", tostring(game.PlaceId), tostring(game.GameId), tostring(game.Name))'
    try:
        answer = luau(code, "Edit", 60)
    except Exception as error:  # noqa: BLE001 - a failed read is a refusal, not a crash
        return "?", "?", "could not read: " + str(error)[:120]
    parts = answer.strip().split("|", 2)
    while len(parts) < 3:
        parts.append("?")
    return parts[0].strip(), parts[1].strip(), parts[2].strip()


def allow_non_beta(reason: str) -> None:
    """The only bypass. It is loud, and it is never allowed for BETA."""
    global ALLOW_NON_BETA
    ALLOW_NON_BETA = True
    print(f"[deploy] WARNING: cloud-place guard bypassed: {reason}. This is not allowed for BETA.")


def assert_cloud_place() -> bool:
    """Refuse every write unless the open place is the BETA cloud place."""
    place, game_id, name = place_identity()
    if ALLOW_NON_BETA:
        print(f"[deploy] WARNING: cloud-place guard bypassed: saw PlaceId={place} GameId={game_id} Name={name}; this is not allowed for BETA.")
        return True
    if place == EXPECTED_PLACE_ID and game_id == EXPECTED_GAME_ID:
        return True
    print(f"[deploy] REFUSED: cloud-place guard saw PlaceId={place} GameId={game_id} Name={name}; this is not BETA (PlaceId {EXPECTED_PLACE_ID}, GameId {EXPECTED_GAME_ID}). No write was made.")
    return False


def repo_files() -> list[tuple[Path, str]]:
    """Every .luau file under src, with the place path it belongs to. No hand-written list."""
    out: list[tuple[Path, str]] = []
    for folder, place in FOLDERS:
        base = SRC / folder
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.luau")):
            rel = path.relative_to(base).with_suffix("")
            out.append((path, place + "." + ".".join(rel.parts)))
    return out


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def long_string(source: str) -> tuple[str, str]:
    level = 1
    while ("]" + "=" * level + "]") in source:
        level += 1
    return "[" + "=" * level + "[", "]" + "=" * level + "]"


def escaped(source: str) -> str:
    """The text as a Luau double-quoted string made only of ASCII.

    Pass 167: a source written through a long string lost every byte above 127 - the bridge carries the request as
    text, and a `·` came back as `Â·`, written twice. So every byte outside 32..126, plus the quote and the
    backslash, is sent as a Lua decimal escape: the request is pure ASCII, and the place assembles the exact UTF-8
    bytes. Nothing above 127 is ever sent literally again.
    """
    out = ['"']
    for byte in source.encode("utf-8"):
        if 32 <= byte <= 126 and byte not in (34, 92):
            out.append(chr(byte))
        else:
            out.append("\\%03d" % byte)
    out.append('"')
    return "".join(out)


# How many times a pass had to stop Play because something else had started it.
PLAY_STOPS = 0


def mode() -> str:
    text = call("get_studio_state", 40)
    return "Play" if "Mode: Play" in text else ("Edit" if "Mode: Edit" in text else "unknown")


def ensure_edit() -> str:
    """Read the studio mode, and stop Play if something started it. The owner's own window does this mid-pass."""
    global PLAY_STOPS
    state = mode()
    if state == "Play":
        call("start_stop_play", 120, is_start=False)
        PLAY_STOPS += 1
        state = mode()
        print(f"[deploy] something put the place into Play; stopped it (stop {PLAY_STOPS}), mode now {state}")
    return state


def push_one(place_path: str, source: str, datamodel: str = "Edit") -> str:
    if not assert_cloud_place():
        return "REFUSED cloud-place guard"
    if datamodel == "Edit":
        state = ensure_edit()
        if state != "Edit":
            return f"NOT-EDIT {place_path}: mode is {state}"
    segments = place_path.split(".")
    walk = "\n".join(
        f'local n{index} = n{index - 1}:FindFirstChild("{seg}", true)'
        for index, seg in enumerate(segments[1:-1], start=1)
    )
    literal = escaped(source)
    script = (
        f'local n0 = game:GetService("{segments[0]}")\n'
        f"{walk}\n"
        f'local target = n{len(segments) - 2}\n'
        f'if not target then return "MISSING " .. "{place_path}" end\n'
        f'local s = target:FindFirstChild("{segments[-1]}", true)\n'
        f'if not s then return "MISSING-LEAF " .. "{place_path}" end\n'
        f"local expected = {literal}\n"
        f"s.Source = expected\n"
        "-- verify the true text, not the escaped one: a row that differs only in encoding is a fault\n"
        "local got = s.Source\n"
        "if got ~= expected then\n"
        "\tfor i = 1, math.min(#got, #expected) do\n"
        "\t\tif string.byte(got, i) ~= string.byte(expected, i) then\n"
        "\t\t\treturn string.format(\"FAULT %s at byte %d: expected U+%04X, place has U+%04X\", "
        "s:GetFullName(), i, string.byte(expected, i), string.byte(got, i))\n"
        "\t\tend\n"
        "\tend\n"
        "\treturn string.format(\"FAULT %s: length %d expected, place has %d\", s:GetFullName(), #expected, #got)\n"
        "end\n"
        f'return string.format("OK %s %d lines", s:GetFullName(), {len(source.splitlines())})\n'
    )
    return luau(script, datamodel)


def place_sources(place_paths: list[str]) -> dict[str, str | None]:
    """The Source of each place script, in chunks so one call is not a megabyte.

    The bridge turns a returned table into the text "[Complex Table]", so the sources come back as one string with
    a marker between them.
    """
    found: dict[str, str | None] = {}
    for start in range(0, len(place_paths), CHUNK):
        chunk = place_paths[start:start + CHUNK]
        rows = []
        for place_path in chunk:
            segments = place_path.split(".")
            walk = "\n".join(
                f'local n{index} = n{index - 1} and n{index - 1}:FindFirstChild("{seg}", true)'
                for index, seg in enumerate(segments[1:-1], start=1)
            )
            rows.append(
                f'do\n\tlocal n0 = game:GetService("{segments[0]}")\n{walk}\n'
                f'\tlocal s = n{len(segments) - 2} and n{len(segments) - 2}:FindFirstChild("{segments[-1]}", true)\n'
                f'\tif s then out[#out + 1] = "@@FILE@@{place_path}\\n" .. s.Source .. "\\n@@END@@" end\nend'
            )
        code = "local out = {}\n" + "\n".join(rows) + '\nreturn table.concat(out, "\\n")'
        answer = luau(code, "Edit")
        for place_path, source in re.findall(r"@@FILE@@(.*?)\n(.*?)\n@@END@@", answer, re.DOTALL):
            found[place_path] = source
        # a big source can be cut from the answer, so a path with no block is fetched on its own
        for place_path in chunk:
            if place_path not in found:
                found.update(_place_source_one(place_path))
    return found


def _place_source_one(place_path: str) -> dict[str, str | None]:
    segments = place_path.split(".")
    walk = "\n".join(
        f'local n{index} = n{index - 1} and n{index - 1}:FindFirstChild("{seg}", true)'
        for index, seg in enumerate(segments[1:-1], start=1)
    )
    code = (
        f'local n0 = game:GetService("{segments[0]}")\n{walk}\n'
        f'\tlocal s = n{len(segments) - 2} and n{len(segments) - 2}:FindFirstChild("{segments[-1]}", true)\n'
        f'if s then return "@@FILE@@{place_path}\\n" .. s.Source .. "\\n@@END@@" end\n'
        f'return "no script"'
    )
    answer = luau(code, "Edit")
    for found_path, source in re.findall(r"@@FILE@@(.*?)\n(.*?)\n@@END@@", answer, re.DOTALL):
        return {found_path: source}
    return {place_path: None}


def build_table(rows: list[tuple[Path, str, str, str]]) -> str:
    """file | place path | repo hash | place hash | same or different."""
    lines = ["| file | place path | repo | place | same |", "| --- | --- | --- | --- | --- |"]
    for path, place_path, repo_hash, place_hash in rows:
        same = "same" if repo_hash == place_hash else "**different**"
        lines.append(f"| `{path.relative_to(ROOT).as_posix()}` | `{place_path}` | `{repo_hash[:12]}` | "
                     f"`{place_hash[:12]}` | {same} |")
    return "\n".join(lines)


def check(write_doc: bool) -> int:
    files = repo_files()
    sources = place_sources([place for _path, place in files])
    rows = []
    missing = []
    different = 0
    for path, place_path in files:
        # a trailing newline is not a code difference: compare the text as it is written
        text = path.read_text(encoding="utf-8").rstrip("\n")
        repo_hash = sha(text)
        source = sources.get(place_path)
        if source is None:
            missing.append(place_path)
            rows.append((path, place_path, repo_hash, "no script"))
            different += 1
            continue
        place_hash = sha(source.rstrip("\n"))
        rows.append((path, place_path, repo_hash, place_hash))
        if place_hash != repo_hash:
            different += 1
    table = build_table(rows)
    print(table)
    print(f"\n{len(files)} files, {len(files) - different} same, {different} different")
    if missing:
        print("no script in the place for: " + ", ".join(missing))
    if write_doc:
        DOC.write_text(
            "# The deploy table: the repo against the place\n\n"
            "Run this from the repo root before any save:\n\n"
            "```\n"
            "python3 tools/deploy.py check          # prints the table, exits 1 while a row differs\n"
            "python3 tools/deploy.py push <changed-file>  # pushes only the named changed files\n"
            "python3 tools/deploy.py check --doc    # the same check, and writes this file\n"
            "```\n\n"
            "**Refuse the save while any row says different.** A place that is not the repo is not evidence of\n"
            "anything: it is the exact hole the fixed 19-file list left open while 114 files sat in `src/`.\n\n"
            f"{table}\n\n{len(files)} files, {len(files) - different} same, {different} different.\n",
            encoding="utf-8",
        )
        print(f"wrote {DOC.relative_to(ROOT)}")
    return 0 if different == 0 else 1


class DeployError(Exception):
    """A changed-list or deploy request that must be refused before any write."""


def select_changed(files: list[tuple[Path, str]], names: list[str]) -> list[tuple[Path, str]]:
    """The exact repo files named in the changed list, or DeployError. Never returns all files."""
    if not names:
        raise DeployError("push needs the changed list by name; no names means no writes")
    selected: list[tuple[Path, str]] = []
    seen: set[Path] = set()
    for raw in names:
        name = raw.strip().replace("\\", "/")
        if name.startswith("./"):
            name = name[2:]
        for prefix in ("projects/hidden-gems-beta/src/", "src/"):
            if name.startswith(prefix):
                name = name[len(prefix):]
        if not name:
            raise DeployError(f"empty changed file name {raw!r}")
        matches = []
        for path, place_path in files:
            rel = path.relative_to(SRC).as_posix()
            if name == rel or name == path.as_posix() or ("/" not in name and name == path.name):
                matches.append((path, place_path))
        if not matches:
            raise DeployError(f"unknown changed file {raw!r}: name an exact repo path or file under src")
        if len(matches) > 1:
            raise DeployError(f"ambiguous changed file {raw!r}: use the repo path")
        path, place_path = matches[0]
        if path not in seen:
            seen.add(path)
            selected.append((path, place_path))
    return selected


def push(names: list[str]) -> int:
    if not assert_cloud_place():
        return 2
    files = repo_files()
    try:
        chosen = select_changed(files, names)
    except DeployError as error:
        print(f"refused: {error}")
        return 2
    for path, place_path in chosen:
        print(f"push {path.relative_to(ROOT).as_posix()} -> {place_path}")
    pushed = 0
    failed = []
    for path, place_path in chosen:
        answer = push_one(place_path, path.read_text(encoding="utf-8"))
        if answer.startswith("OK"):
            pushed += 1
        else:
            failed.append(f"{place_path}: {answer}")
            print(answer)
    print(f"pushed {pushed} of {len(chosen)}")
    if failed:
        print("stopped: " + "; ".join(failed))
        return 2
    return 0


def main(argv: list[str]) -> int:
    action = argv[0] if argv else "list"
    if action == "list":
        files = repo_files()
        for path, place_path in files:
            print(f"{path.relative_to(ROOT).as_posix()} -> {place_path}")
        print(f"{len(files)} files")
        return 0
    if action == "push":
        names = argv[1:]
        if "--allow-non-beta" in names:
            names = [name for name in names if name != "--allow-non-beta"]
            allow_non_beta("--allow-non-beta on the command line")
        return push(names)
    if action == "check":
        return check("--doc" in argv)
    print(f"unknown action {action}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
