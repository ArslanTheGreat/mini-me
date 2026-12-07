"""Roblox production: scaffold a Rojo project, materialize model output, build it.

Stdlib only. The external binaries are installed into ``lead-agent-system/.tools/`` by
``scripts/setup_tools.sh`` and located there (or on PATH):

* ``rojo``         — builds a ``.rbxlx`` place from the project tree,
* ``luau``         — runs pure modules headlessly, without Studio,
* ``luau-analyze`` — strict type check for pure Luau (no Roblox API definitions),
* ``selene``       — style lint, needs a working Roblox standard library.

On this host selene 0.33.0 fails to load its Roblox std (it errors on any file with
``std = "roblox"``), so ``verify(lint=True)`` type checks with ``luau-analyze`` instead.
Roblox-bound scripts under ``src/server`` and ``src/client`` cannot be checked outside
Studio; only ``src/shared`` and ``tests`` are pure enough to gate on.

Nothing here plays a game or talks to Roblox; that is the playtest/publish stage.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS_DIR = ROOT / ".tools"
TEMPLATE_DIR = ROOT / "toolbox" / "roblox"
SETUP_HINT = "bash scripts/setup_tools.sh"
TIMEOUT_SECONDS = 300

FENCE = re.compile(r"```(?P<lang>[A-Za-z0-9_+-]*)[ \t]*\r?\n(?P<body>.*?)```", re.S)
MARKER = re.compile(r"^\s*--\s*file:\s*(?P<path>\S+)\s*$")
SPEC_GLOB = "tests/*.spec.luau"


class ToolMissing(Exception):
    """A required binary is not installed."""

    def __init__(self, tool: str) -> None:
        super().__init__(
            f"{tool} not found in {TOOLS_DIR} or PATH — run `{SETUP_HINT}`"
        )
        self.tool = tool


class ArtifactError(Exception):
    """Scaffold or artifact input cannot be used as given."""


@dataclass(frozen=True)
class ToolResult:
    tool: str
    command: list[str]
    returncode: int
    stdout: str = ""
    stderr: str = ""
    output: Path | None = None

    @property
    def ok(self) -> bool:
        return self.returncode == 0

    def detail(self, limit: int = 600) -> str:
        text = (self.stderr or self.stdout).strip()
        return text[:limit]


# --------------------------------------------------------------------------- tools
def locate(tool: str) -> Path:
    """Return the binary's path, preferring ``.tools/`` over PATH."""
    candidate = TOOLS_DIR / tool
    if candidate.is_file() and os.access(candidate, os.X_OK):
        return candidate
    found = shutil.which(tool)
    if found:
        return Path(found)
    raise ToolMissing(tool)


def available(tool: str) -> bool:
    try:
        locate(tool)
    except ToolMissing:
        return False
    return True


def _run(tool: str, args: list[str], *, cwd: Path, output: Path | None = None) -> ToolResult:
    binary = locate(tool)
    command = [str(binary), *args]
    try:
        proc = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
            cwd=str(cwd),
        )
    except subprocess.TimeoutExpired:
        return ToolResult(tool, command, 124, stderr=f"timed out after {TIMEOUT_SECONDS}s")
    return ToolResult(
        tool,
        command,
        proc.returncode,
        proc.stdout,
        proc.stderr,
        output if proc.returncode == 0 else None,
    )


# ----------------------------------------------------------------------- scaffold
def scaffold(dest: str | Path, name: str) -> Path:
    """Copy the Rojo template to ``dest`` and rename the project. Refuses a used path."""
    project = Path(dest)
    if project.exists() and (not project.is_dir() or any(project.iterdir())):
        raise ArtifactError(f"destination is not an empty directory: {project}")
    clean_name = " ".join(str(name).split())
    if not clean_name:
        raise ArtifactError("a project name is required")
    if not TEMPLATE_DIR.is_dir():
        raise ArtifactError(f"template is missing: {TEMPLATE_DIR}")

    project.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE_DIR, project, dirs_exist_ok=True)

    manifest_path = project / "default.project.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["name"] = clean_name
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return project


# -------------------------------------------------------------------- materialize
def _target(project: Path, raw: str) -> Path:
    if raw.startswith("/") or re.match(r"^[A-Za-z]:", raw):
        raise ArtifactError(f"absolute path not allowed: {raw}")
    if "\\" in raw:
        raise ArtifactError(f"backslashes not allowed, use forward slashes: {raw}")
    if not raw.lower().endswith(".luau"):
        raise ArtifactError(f"only .luau targets are written, got: {raw}")
    parts = Path(raw).parts
    if any(part in ("..", "") for part in parts):
        raise ArtifactError(f"path traversal not allowed: {raw}")
    target = (project / Path(raw)).resolve()
    if project not in target.parents:
        raise ArtifactError(f"target escapes the project: {raw}")
    return target


def materialize(artifact_text: str, project_dir: str | Path) -> list[Path]:
    """Write every fenced block whose first line is ``-- file: <path>.luau``.

    All-or-nothing: every block is validated before anything is written, so a hostile
    or malformed artifact cannot leave a half-written project behind.
    """
    project = Path(project_dir).resolve()
    if not project.is_dir():
        raise ArtifactError(f"project directory does not exist: {project}")

    planned: dict[Path, str] = {}
    for block in FENCE.finditer(artifact_text):
        body = block.group("body")
        first, _, rest = body.partition("\n")
        marker = MARKER.match(first)
        if marker is None:
            continue  # illustrative snippet, not a file
        target = _target(project, marker.group("path"))
        if target in planned:
            raise ArtifactError(f"duplicate target in artifact: {marker.group('path')}")
        planned[target] = rest.rstrip() + "\n"

    if not planned:
        raise ArtifactError(
            "no `-- file: src/....luau` blocks found; nothing to materialize"
        )

    written: list[Path] = []
    for target in sorted(planned):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(planned[target], encoding="utf-8")
        written.append(target)
    return written


# ------------------------------------------------------------------------- checks
def project_manifest(project_dir: str | Path) -> Path:
    manifest = Path(project_dir) / "default.project.json"
    if not manifest.is_file():
        raise ArtifactError(f"not a Rojo project (no default.project.json): {manifest.parent}")
    return manifest


def rojo_build(project_dir: str | Path, out: str | Path | None = None) -> ToolResult:
    project = Path(project_dir).resolve()
    manifest = project_manifest(project)
    name = json.loads(manifest.read_text(encoding="utf-8")).get("name") or "game"
    target = Path(out).expanduser() if out else project / "build" / f"{name}.rbxlx"
    if not target.is_absolute():
        target = (Path.cwd() / target).resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    result = _run("rojo", ["build", str(manifest), "-o", str(target)], cwd=project, output=target)
    return result


def luau_analyze(project_dir: str | Path, paths: list[str] | None = None) -> ToolResult:
    """Strict type check for the pure Luau in a project.

    Defaults to ``src/shared`` and ``tests``: those may not touch Roblox globals. Code
    that calls ``game``/``Instance`` has to be checked inside Studio.
    """
    project = Path(project_dir).resolve()
    project_manifest(project)
    targets = paths or [name for name in ("src/shared", "tests") if (project / name).is_dir()]
    if not targets:
        raise ArtifactError(f"no src/shared/ or tests/ to type check in {project}")
    return _run("luau-analyze", ["--mode=strict", *targets], cwd=project)


#: Lint rejections that mean "the checker could not load its Roblox std", not "bad code".
SELENE_STD_FAILURE = "Error getting metadata of check"


def selene_check(project_dir: str | Path) -> ToolResult:
    """Style lint. Needs a Roblox standard library that selene can load."""
    project = Path(project_dir).resolve()
    project_manifest(project)
    directories = [name for name in ("src", "tests") if (project / name).is_dir()]
    if not directories:
        raise ArtifactError(f"no src/ or tests/ to lint in {project}")
    return _run("selene", ["check", *directories], cwd=project)


def luau_test(project_dir: str | Path) -> list[ToolResult]:
    """Run every ``tests/*.spec.luau`` with the standalone luau binary."""
    project = Path(project_dir).resolve()
    project_manifest(project)
    specs = sorted(project.glob(SPEC_GLOB))
    if not specs:
        raise ArtifactError(f"no {SPEC_GLOB} files in {project}")
    results = []
    for spec in specs:
        relative = spec.relative_to(project)
        results.append(_run("luau", [str(relative)], cwd=project))
    return results


@dataclass
class Verification:
    results: list[ToolResult] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return all(result.ok for result in self.results)

    def failures(self) -> list[ToolResult]:
        return [result for result in self.results if not result.ok]


def verify(
    project_dir: str | Path,
    *,
    lint: bool = True,
    test: bool = True,
    selene: bool = False,
) -> Verification:
    """Build, and optionally type check, test and lint a project.

    ``lint`` is ``luau-analyze`` (works everywhere); ``selene`` is opt-in because it needs
    a loadable Roblox standard library. Raises ToolMissing when a tool is not installed.
    """
    verification = Verification()
    verification.results.append(rojo_build(project_dir))
    if lint:
        verification.results.append(luau_analyze(project_dir))
    if test:
        verification.results.extend(luau_test(project_dir))
    if selene:
        verification.results.append(selene_check(project_dir))
    return verification
