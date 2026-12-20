#!/usr/bin/env python3
"""Luau module audit for the beta project and the map project (Pass 114, TEST ONLY).

Walks every `.luau` file in `projects/hidden-gems-beta` and `projects/hidden-gems`,
finds every `require` of a project module, and checks whether the target file exists at
that path. Reports three fault classes:
  * missing-target   - no target file at the required path;
  * case-mismatch    - a target exists, but the name case differs from disk (Windows risk);
  * duplicate-name   - two files resolve to the same module name.

Also lists modules that nothing requires. This tool reports only; it never edits source.
Exit codes: 0 when no module fault is found, 1 when any fault is found, 2 when no parser
context can be built. Faults exit 1.

Usage:
    python3 scripts/test/luau_module_audit.py
    python3 scripts/test/luau_module_audit.py --log captures/pickaxe-feel-pass114/module-audit.log
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
MAP = ROOT / "projects" / "hidden-gems"
DEFAULT_LOG = ROOT / "captures" / "pickaxe-feel-pass114" / "module-audit.log"
EXCLUDED_PARTS = {".git", ".tools", "node_modules", "__pycache__"}
# These six BETA files are top-level server scripts in the live place and in the map
# Server/Top tree; their own `script.Parent.BetaServer` requires prove that placement.
BETA_TOP = {"GemGrowth", "GemkinMine", "OreArt", "OreBreak", "OreRevamp", "Outfitters"}


def luau_files() -> list[Path]:
    found = []
    for base in (BETA, MAP):
        for path in base.rglob("*.luau"):
            if any(part in EXCLUDED_PARTS for part in path.parts):
                continue
            found.append(path)
    return sorted(found)


def build_tree(name: str, mappings: list[tuple[tuple[str, ...], Path]]) -> dict:
    mods: dict[tuple[str, ...], Path] = {}
    for prefix, target in mappings:
        if target.is_file():
            mods[prefix] = target
        elif target.is_dir():
            for path in sorted(target.glob("*.luau")):
                mods[prefix + (path.stem,)] = path
    return {"name": name, "mods": mods}


def build_trees() -> dict:
    beta = build_tree(
        "beta",
        [
            (("ReplicatedStorage", "Shared"), BETA / "src/shared"),
            (("ServerScriptService", "BetaServer"), BETA / "src/server"),
            (("StarterPlayer", "StarterPlayerScripts", "BetaClient"), BETA / "src/client"),
            (("StarterPlayer", "StarterPlayerScripts", "FieldBag"), BETA / "src/starter/FieldBag.luau"),
        ],
    )
    for key in list(beta["mods"]):
        if key[:2] == ("ServerScriptService", "BetaServer") and key[2] in BETA_TOP:
            beta["mods"][("ServerScriptService", key[2])] = beta["mods"].pop(key)
    flat = build_tree(
        "map-flat",
        [
            (("ReplicatedStorage", "Shared"), MAP / "Shared"),
            (("ServerScriptService", "BetaServer"), MAP / "Server"),
            (("StarterPlayer", "StarterPlayerScripts", "BetaClient"), MAP / "Client"),
        ],
    )
    for path in sorted((MAP / "Server/Top").glob("*.luau")):
        flat["mods"][("ServerScriptService", path.stem)] = path
    for path in sorted((MAP / "Client/Top").glob("*.luau")):
        flat["mods"][("StarterPlayer", "StarterPlayerScripts", path.stem)] = path
    src = build_tree(
        "map-src",
        [
            (("ReplicatedStorage", "Shared"), MAP / "src/shared"),
            (("ServerScriptService", "Server"), MAP / "src/server"),
            (("StarterPlayer", "StarterPlayerScripts", "Client"), MAP / "src/client"),
        ],
    )
    archive = build_tree("archive", [])
    for path in sorted((BETA / "extracted/village/scripts").glob("*.luau")):
        stem = re.sub(r"^\d+_", "", path.stem)
        archive["mods"][tuple(stem.split("__"))] = path
    file_tree: dict[Path, dict] = {}
    file_vpath: dict[Path, tuple[str, ...]] = {}
    for tree in (beta, flat, src, archive):
        for key, path in tree["mods"].items():
            if path in file_vpath:
                continue
            file_tree[path] = tree
            file_vpath[path] = key
    return {
        "trees": {"beta": beta, "map-flat": flat, "map-src": src, "archive": archive},
        "file_tree": file_tree,
        "file_vpath": file_vpath,
    }


def strip_comment(line: str) -> str:
    quote = None
    i = 0
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == quote and (i == 0 or line[i - 1] != "\\"):
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch == "-" and line[i:i + 2] == "--":
            return line[:i]
        i += 1
    return line


def strip_type_casts(expr: str) -> str:
    expr = expr.strip()
    while True:
        match = re.match(r"^\(\s*(.+?)\s*::\s*[^()]+\)(.*)$", expr)
        if not match:
            break
        expr = match.group(1) + match.group(2)
    if expr.startswith("(") and expr.endswith(")"):
        inner = expr[1:-1].strip()
        if inner and not inner.startswith("("):
            return inner
    return expr.strip()


def parse_chain(expr: str, aliases: dict[str, tuple[str, ...]], vpath: tuple[str, ...] | None):
    expr = strip_type_casts(expr)
    if " or " in expr:
        expr = expr.split(" or ", 1)[0].strip()
    match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)", expr)
    if not match:
        return None
    base = match.group(1)
    rest = expr[match.end():]
    if base == "game":
        node: tuple[str, ...] = ()
    elif base == "script":
        if vpath is None:
            return None
        node = vpath
    elif base in aliases:
        node = aliases[base]
    elif base == "Shared":
        node = ("ReplicatedStorage", "Shared")
    elif base in (
        "ReplicatedStorage", "ServerScriptService", "StarterPlayer",
        "StarterPlayerScripts", "Workspace", "Players", "Lighting", "SoundService",
    ):
        node = (base,)
    else:
        return None
    i = 0
    while i < len(rest):
        if rest[i].isspace():
            i += 1
            continue
        if rest[i] == ".":
            i += 1
            field = re.match(r"[A-Za-z_][A-Za-z0-9_]*", rest[i:])
            if not field:
                break
            name = field.group(0)
            i += len(name)
            if name == "Parent":
                node = node[:-1]
            elif name in ("start", "stop", "step", "new", "Destroy", "Connect"):
                pass
            else:
                node = node + (name,)
        elif rest[i] == ":":
            i += 1
            call = re.match(r"([A-Za-z_][A-Za-z0-9_]*)\s*\((.*?)\)", rest[i:])
            if not call:
                break
            method, arg = call.group(1), call.group(2)
            i += len(call.group(0))
            if method == "GetService":
                sm = re.match(r"^[\"']([^\"']+)[\"']", arg.strip())
                if not sm:
                    return None
                node = (sm.group(1),)
            elif method in ("WaitForChild", "FindFirstChild", "FindFirstChildOfClass"):
                sm = re.match(r"^[\"']([^\"']+)[\"']", arg.strip())
                if not sm:
                    return None
                node = node + (sm.group(1),)
            else:
                return None
        else:
            break
    if rest[i:].strip():
        return None
    return node


def extract_call_arg(line: str, open_idx: int) -> str:
    """Return the text inside the parentheses that start at open_idx."""
    depth = 0
    i = open_idx
    quote = None
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == quote and (i == 0 or line[i - 1] != "\\"):
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return line[open_idx + 1:i].strip()
        i += 1
    return ""


def require_calls(line: str):
    for match in re.finditer(r"(?<![.\w])require\s*\(", line):
        yield match.group(0).strip(), extract_call_arg(line, match.end() - 1)
    for match in re.finditer(r"pcall\s*\(\s*require\s*,", line):
        open_idx = line.find("(", match.start())
        inner = extract_call_arg(line, open_idx)
        if "," in inner:
            yield "pcall(require,", inner.split(",", 1)[1].strip()


def parse_aliases(line: str, aliases: dict[str, tuple[str, ...]], vpath) -> None:
    for match in re.finditer(r"(?:local\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*([^;]+)", line):
        name, expr = match.group(1), match.group(2).strip()
        first = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)", expr)
        if not first:
            continue
        base = first.group(1)
        if base in (
            "game", "script", "Shared", "ReplicatedStorage", "ServerScriptService",
            "StarterPlayer", "StarterPlayerScripts",
        ) or base in aliases:
            node = parse_chain(expr, aliases, vpath)
            if node is not None:
                aliases[name] = node


def relative_target(source: Path, raw: str) -> tuple[Path | None, Path | None]:
    """Resolve a ./ or ../ require; return (exact_path, case_mismatch_path)."""
    raw_path = Path(os.path.normpath(str(source.parent / raw)))
    candidate = raw_path if raw_path.suffix == ".luau" else raw_path.with_suffix(".luau")
    try:
        rel_parts = candidate.resolve().relative_to(ROOT.resolve()).parts
    except ValueError:
        rel_parts = candidate.parts
    current = ROOT
    mismatch = False
    for part in rel_parts:
        exact = current / part
        if exact.exists():
            current = exact
            continue
        found = None
        if current.is_dir():
            for child in current.iterdir():
                if child.name.lower() == part.lower():
                    found = child
                    break
        if found is None:
            return None, None
        mismatch = True
        current = found
    return (current if not mismatch else None), (current if mismatch else None)


def scan_requires(source: Path, tree: dict | None, vpath):
    text = source.read_text(encoding="utf-8", errors="replace")
    aliases: dict[str, tuple[str, ...]] = {}
    entries = []
    for line_no, raw_line in enumerate(text.splitlines(), 1):
        line = strip_comment(raw_line)
        if not line.strip():
            continue
        parse_aliases(line, aliases, vpath)
        for call, arg in require_calls(line):
            arg = arg.strip()
            if not arg:
                continue
            if arg[0] in "\"'":
                value = arg.strip("\"'")
                if value.startswith("@"):
                    entries.append({"line": line_no, "arg": arg, "kind": "external"})
                elif value.startswith("."):
                    entries.append({"line": line_no, "arg": arg, "kind": "relative", "value": value})
                else:
                    entries.append({"line": line_no, "arg": arg, "kind": "unknown"})
                continue
            if tree is None:
                entries.append({"line": line_no, "arg": arg, "kind": "dynamic"})
                continue
            node = parse_chain(arg, aliases, vpath)
            if node is None:
                entries.append({"line": line_no, "arg": arg, "kind": "dynamic"})
            else:
                entries.append({"line": line_no, "arg": arg, "kind": "virtual", "node": node})
    return entries


def audit(log_path: Path = DEFAULT_LOG) -> dict:
    built = build_trees()
    trees = built["trees"]
    file_tree = built["file_tree"]
    file_vpath = built["file_vpath"]
    files = luau_files()
    faults: list[dict] = []
    details: list[str] = []
    fault_files: set[Path] = set()
    referenced: set[Path] = set()
    dynamic_skips = 0
    requires_checked = 0
    external = 0

    # Duplicate class 1: two files in one folder whose names differ only by case.
    by_lower = defaultdict(list)
    for path in files:
        by_lower[(str(path.parent), path.name.lower())].append(path)
    for group in by_lower.values():
        if len(group) > 1:
            faults.append({"kind": "duplicate-name", "files": sorted(group)})
            for path in group:
                fault_files.add(path)

    # Duplicate class 2: two map layouts resolve the same virtual module path.
    flat_mods = trees["map-flat"]["mods"]
    src_mods = trees["map-src"]["mods"]
    for node in sorted(set(flat_mods) & set(src_mods)):
        pair = sorted([flat_mods[node], src_mods[node]])
        faults.append({"kind": "duplicate-name", "files": pair, "virtual": ".".join(node)})
        for path in pair:
            fault_files.add(path)

    for source in files:
        tree = file_tree.get(source)
        vpath = file_vpath.get(source)
        if tree is None and "tools" in source.parts and "probe" in source.parts:
            tree = trees["beta"]
        for entry in scan_requires(source, tree, vpath):
            if entry["kind"] in ("external", "unknown"):
                external += entry["kind"] == "external"
                continue
            if entry["kind"] == "dynamic":
                dynamic_skips += 1
                details.append(
                    "SKIP dynamic %s:%d require(%s)"
                    % (str(source.relative_to(ROOT)), entry["line"], entry["arg"])
                )
                continue
            requires_checked += 1
            if entry["kind"] == "relative":
                exact, mismatch = relative_target(source, entry["value"])
                if exact is not None:
                    referenced.add(exact.resolve())
                elif mismatch is not None:
                    fault_files.add(source)
                    msg = (
                        "FAULT case-mismatch %s:%d require(%s) -> %s"
                        % (str(source.relative_to(ROOT)), entry["line"], entry["arg"], str(mismatch.relative_to(ROOT)))
                    )
                    faults.append({"kind": "case-mismatch", "line": msg})
                else:
                    fault_files.add(source)
                    msg = (
                        "FAULT missing-target %s:%d require(%s) -> %s"
                        % (str(source.relative_to(ROOT)), entry["line"], entry["arg"], entry["value"])
                    )
                    faults.append({"kind": "missing-target", "line": msg})
                continue
            node = entry["node"]
            mods = tree["mods"]
            if node in mods:
                referenced.add(mods[node].resolve())
                continue
            lower = {tuple(part.lower() for part in key): key for key in mods}
            lnode = tuple(part.lower() for part in node)
            if lnode in lower:
                actual = mods[lower[lnode]]
                fault_files.add(source)
                msg = (
                    "FAULT case-mismatch %s:%d require(%s) -> %s (disk: %s)"
                    % (str(source.relative_to(ROOT)), entry["line"], entry["arg"], ".".join(node),
                       str(actual.relative_to(ROOT)))
                )
                faults.append({"kind": "case-mismatch", "line": msg})
            else:
                fault_files.add(source)
                msg = (
                    "FAULT missing-target %s:%d require(%s) -> %s"
                    % (str(source.relative_to(ROOT)), entry["line"], entry["arg"], ".".join(node))
                )
                faults.append({"kind": "missing-target", "line": msg})

    # Expand duplicate-name entries into detail log lines.
    fault_lines: list[str] = []
    for fault in faults:
        if fault["kind"] == "missing-target" or fault["kind"] == "case-mismatch":
            fault_lines.append(fault["line"])
        else:
            pair = fault["files"]
            if "virtual" in fault:
                fault_lines.append(
                    "FAULT duplicate-name %s + %s -> %s"
                    % (str(pair[0].relative_to(ROOT)), str(pair[1].relative_to(ROOT)), fault["virtual"])
                )
            else:
                fault_lines.append(
                    "FAULT duplicate-name %s + %s (case collision)"
                    % (str(pair[0].relative_to(ROOT)), str(pair[1].relative_to(ROOT)))
                )

    referenced_resolved = {path.resolve() for path in referenced}
    unused = [path for path in files if path.resolve() not in referenced_resolved]
    clean_modules = len(files) - len(fault_files)
    counts = Counter(fault["kind"] for fault in faults)
    lines = [
        "# Luau module audit - beta project and map project (Pass 114, TEST ONLY)",
        "# roots: projects/hidden-gems-beta, projects/hidden-gems",
        "# trees: beta, map-flat (HL/LM map copies), map-src (Glasswater map source), archive",
    ]
    for path in files:
        rel = str(path.relative_to(ROOT))
        if path in fault_files:
            lines.append("MODULE FAULT %s" % rel)
        else:
            lines.append("MODULE CLEAN %s" % rel)
    lines.extend(details)
    lines.extend(sorted(fault_lines))
    for path in unused:
        lines.append("UNUSED %s" % str(path.relative_to(ROOT)))
    summary = (
        "SUMMARY files=%d clean_modules=%d fault_modules=%d requires_checked=%d "
        "dynamic_skipped=%d external=%d faults=%d missing=%d case=%d duplicate=%d "
        "fixed=0 left=%d unused=%d"
        % (len(files), clean_modules, len(fault_files), requires_checked, dynamic_skips, external,
           len(faults), counts["missing-target"], counts["case-mismatch"], counts["duplicate-name"],
           len(faults), len(unused))
    )
    lines.append(summary)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "files": len(files),
        "clean_modules": clean_modules,
        "fault_modules": len(fault_files),
        "requires_checked": requires_checked,
        "dynamic_skipped": dynamic_skips,
        "faults": len(faults),
        "missing": counts["missing-target"],
        "case": counts["case-mismatch"],
        "duplicate": counts["duplicate-name"],
        "unused": len(unused),
        "summary": summary,
        "log": str(log_path),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit project module requires in beta and map projects.")
    parser.add_argument(
        "--log",
        default=str(DEFAULT_LOG),
        help="capture log path (default: captures/pickaxe-feel-pass114/module-audit.log)",
    )
    args = parser.parse_args()
    result = audit(Path(args.log))
    print(result["summary"])
    print("log: %s" % result["log"])
    return 1 if result["faults"] else 0


if __name__ == "__main__":
    sys.exit(main())
