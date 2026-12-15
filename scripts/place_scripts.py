#!/usr/bin/env python3
"""Read the scripts out of a Roblox place file and compare them with the repo.

    python3 scripts/place_scripts.py extract --place X.rbxlx --out build/place-src
    python3 scripts/place_scripts.py diff    --place X.rbxlx --src projects/hidden-gems-beta/src

`extract` finds every Script, LocalScript and ModuleScript in the place file, writes each one as a
plain .luau file at its place path under the output folder, and writes manifest.json: place path ->
sha256 of the script text.

`diff` compares the scripts in the place file with the .luau files under --src, using the same folder
mapping as tools/deploy.py:

    src/shared -> ReplicatedStorage.Shared
    src/server -> ServerScriptService.BetaServer
    src/client -> StarterPlayer.StarterPlayerScripts.BetaClient

It prints one line per script: same, place only, repo only, or differs with the first line that
differs. Exit code is 0 when every script is the same and 1 when any script differs.

Only XML place files (.rbxlx) are supported: a Rojo build, or a place export saved as XML. Binary
.rbxl files cannot be read with the Python standard library, so export or build as .rbxlx instead.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET
from typing import Any

SCRIPT_CLASSES = ("Script", "LocalScript", "ModuleScript")

# repo folder under --src -> place folder
FOLDER_MAP = (
    ("shared", "ReplicatedStorage.Shared"),
    ("server", "ServerScriptService.BetaServer"),
    ("client", "StarterPlayer.StarterPlayerScripts.BetaClient"),
)

BINARY_MAGIC = b"<roblox!"
SAFE_NAME = re.compile(r"[^A-Za-z0-9 _.-]")


class PlaceError(Exception):
    """The place file cannot be read as an XML .rbxlx file."""


def _check_xml(path: pathlib.Path) -> None:
    if not path.is_file():
        raise PlaceError("place file not found: %s" % path)
    with open(path, "rb") as fh:
        head = fh.read(64)
    stripped = head.lstrip(b"\xef\xbb\xbf \t\r\n")
    if head.startswith(BINARY_MAGIC) or stripped.startswith(BINARY_MAGIC):
        raise PlaceError(
            "only XML place files (.rbxlx) are supported: binary .rbxl files cannot be read with the "
            "Python standard library. Export or build the place as .rbxlx instead.")
    if not stripped.startswith(b"<"):
        raise PlaceError(
            "only XML place files (.rbxlx) are supported: %s does not start with XML. Export or build "
            "the place as .rbxlx instead." % path)


def _props(item: ET.Element) -> dict[str, str]:
    out: dict[str, str] = {}
    props = item.find("Properties")
    if props is None:
        return out
    for prop in props:
        name = prop.get("name")
        if name:
            out[name] = prop.text or ""
    return out


def read_scripts(place_path: str | pathlib.Path) -> dict[str, dict[str, str]]:
    """Every Script/LocalScript/ModuleScript in the place, as place path -> {class, source}."""
    path = pathlib.Path(place_path)
    _check_xml(path)
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        raise PlaceError("could not parse %s as XML (.rbxlx): %s" % (path, exc)) from exc
    if root.tag != "roblox":
        raise PlaceError("could not parse %s as an .rbxlx place file: root tag is %<%s>"
                         % (path, root.tag))
    found: dict[str, dict[str, str]] = {}

    def walk(item: ET.Element, prefix: tuple[str, ...]) -> None:
        cls = item.get("class") or ""
        name = _props(item).get("Name") or cls or "?"
        here = prefix + (name,)
        if cls in SCRIPT_CLASSES:
            place = ".".join(here)
            if place in found:
                raise PlaceError("two scripts share the place path %s" % place)
            found[place] = {"class": cls, "source": _props(item).get("Source", "")}
        for child in item.findall("Item"):
            walk(child, here)

    for top in root.findall("Item"):
        walk(top, ())
    return found


def _safe_part(part: str) -> str:
    clean = SAFE_NAME.sub("_", part).strip()
    if not clean or clean in (".", ".."):
        return "_"
    return clean


def place_file_path(place_path: str) -> pathlib.Path:
    """ReplicatedStorage.Shared.Config -> ReplicatedStorage/Shared/Config.luau."""
    return pathlib.Path(*[_safe_part(p) for p in place_path.split(".")]).with_suffix(".luau")


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def extract(place_path: str | pathlib.Path, out_dir: str | pathlib.Path) -> dict[str, str]:
    """Write every place script under out_dir and manifest.json; return the manifest."""
    scripts = read_scripts(place_path)
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    manifest: dict[str, str] = {}
    for place, info in sorted(scripts.items()):
        target = out / place_file_path(place)
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as fh:
            fh.write(info["source"])
        manifest[place] = sha256(info["source"])
    with open(out / "manifest.json", "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, sort_keys=True)
        fh.write("\n")
    return manifest


def repo_scripts(src_dir: str | pathlib.Path) -> dict[str, pathlib.Path]:
    """Every .luau file under src_dir, as place path -> repo file."""
    src = pathlib.Path(src_dir)
    if not src.is_dir():
        raise PlaceError("source folder not found: %s" % src)
    out: dict[str, pathlib.Path] = {}
    seen_folder = False
    for folder, place_prefix in FOLDER_MAP:
        base = src / folder
        if not base.is_dir():
            continue
        seen_folder = True
        for path in sorted(base.rglob("*.luau")):
            rel = path.relative_to(base).with_suffix("")
            place = place_prefix + "." + ".".join(rel.parts)
            out[place] = path
    if not seen_folder:
        raise PlaceError("%s holds none of shared/, server/ or client/" % src)
    return out


def _normalise(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")


def first_difference(place_text: str, repo_text: str) -> tuple[int, str | None, str | None] | None:
    """None when the scripts match; else (line number, place line, repo line)."""
    if _normalise(place_text) == _normalise(repo_text):
        return None
    place_lines = _normalise(place_text).split("\n")
    repo_lines = _normalise(repo_text).split("\n")
    for index in range(max(len(place_lines), len(repo_lines))):
        left = place_lines[index] if index < len(place_lines) else None
        right = repo_lines[index] if index < len(repo_lines) else None
        if left != right:
            return index + 1, left, right
    return 1, None, None  # unreachable after the normalised equality check


def diff(place_path: str | pathlib.Path, src_dir: str | pathlib.Path) -> list[dict[str, Any]]:
    """One row per script: {path, status, detail}; status is same/place only/repo only/differs."""
    place = read_scripts(place_path)
    repo = repo_scripts(src_dir)
    rows: list[dict[str, Any]] = []
    for path in sorted(set(place) | set(repo)):
        if path in place and path in repo:
            place_text = place[path]["source"]
            repo_text = repo[path].read_text(encoding="utf-8")
            diff_at = first_difference(place_text, repo_text)
            if diff_at is None:
                rows.append({"path": path, "status": "same", "detail": None})
            else:
                rows.append({"path": path, "status": "differs", "detail": diff_at})
        elif path in place:
            rows.append({"path": path, "status": "place only", "detail": None})
        else:
            rows.append({"path": path, "status": "repo only", "detail": None})
    return rows


def format_row(row: dict[str, Any]) -> str:
    status = row["status"]
    line = "%-10s %s" % (status, row["path"])
    if status == "differs":
        number, left, right = row["detail"]
        line += ": line %d: place %s | repo %s" % (
            number,
            "(no line)" if left is None else json.dumps(left),
            "(no line)" if right is None else json.dumps(right),
        )
    return line


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="place_scripts.py",
        description="Read Script/LocalScript/ModuleScript sources from an XML .rbxlx place file and "
                    "compare them with a repo src tree. Only XML .rbxlx is supported; binary .rbxl "
                    "cannot be read with the Python standard library, so export or build as .rbxlx.",
    )
    sub = parser.add_subparsers(dest="verb", required=True)

    ext = sub.add_parser("extract", help="write every place script as .luau plus manifest.json")
    ext.add_argument("--place", required=True, help="XML place file (.rbxlx)")
    ext.add_argument("--out", required=True, help="folder to write scripts and manifest.json into")

    dif = sub.add_parser("diff", help="compare place scripts with a repo src folder")
    dif.add_argument("--place", required=True, help="XML place file (.rbxlx)")
    dif.add_argument("--src", required=True, help="repo src folder (holds shared/, server/, client/)")

    args = parser.parse_args(argv)
    try:
        if args.verb == "extract":
            manifest = extract(args.place, args.out)
            print("extracted %d scripts to %s; manifest.json has %d hashes"
                  % (len(manifest), args.out, len(manifest)))
            return 0
        rows = diff(args.place, args.src)
        for row in rows:
            print(format_row(row))
        counts = {status: 0 for status in ("same", "differs", "place only", "repo only")}
        for row in rows:
            counts[row["status"]] += 1
        print("%d scripts: %d same, %d differs, %d place only, %d repo only"
              % (len(rows), counts["same"], counts["differs"], counts["place only"], counts["repo only"]))
        return 0 if counts["same"] == len(rows) else 1
    except PlaceError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
