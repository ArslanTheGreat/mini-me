"""The bridge trouble doc must name only paths and commands that exist in this repo."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import pathlib
import re
import shlex
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOC = ROOT / "docs" / "BRIDGE-TROUBLE.md"
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

CODE_BLOCK = re.compile(r"```[a-z]*\n(.*?)```", re.DOTALL)
BACKTICK = re.compile(r"`([^`\n]+)`")
COMMAND = re.compile(r"^(?:py\s+-3|python3?)\s+([A-Za-z0-9_./\\-]+\.py)\b(.*)$")
KNOWN_EXT = (".py", ".md", ".json", ".luau", ".sh")


def command_lines(text: str) -> list[str]:
    """Every script command shown in a fenced block."""
    out: list[str] = []
    for block in CODE_BLOCK.findall(text):
        for raw in block.splitlines():
            line = raw.strip()
            if line and not line.startswith(("#", "$", "cd ", "curl", "Get-", "Select-String")):
                out.append(line)
    return out


def repo_paths(text: str) -> list[str]:
    """Backticked repo paths, with line suffixes removed and Windows/env paths skipped."""
    found: list[str] = []
    for token in BACKTICK.findall(text):
        token = token.strip()
        if not token or " " in token or any(mark in token for mark in "<>%$"):
            continue
        token = re.sub(r":[\d,\-]+$", "", token).replace("\\", "/")
        if token.startswith(("http://", "https://", "captures/")):
            continue
        if token.endswith(KNOWN_EXT):
            found.append(token)
    return found


def parser_for(script: pathlib.Path):
    """Load the script's argparse parser without running its main."""
    spec = importlib.util.spec_from_file_location("bridge_doc_" + script.stem, script)
    if spec is None or spec.loader is None:
        raise AssertionError("cannot load script: %s" % script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.build_parser()


def doc_faults(text: str, root: pathlib.Path = ROOT) -> list[str]:
    """Each missing repo path or invalid script command named in the doc."""
    faults: list[str] = []
    for token in repo_paths(text):
        if not (root / token).exists():
            faults.append("path in BRIDGE-TROUBLE.md does not exist in the repo: %s" % token)
    for line in command_lines(text):
        match = COMMAND.match(line)
        if not match:
            continue
        script = match.group(1).replace("\\", "/")
        path = root / script
        if not path.is_file():
            faults.append("command in BRIDGE-TROUBLE.md runs a missing script: %s" % script)
            continue
        rest = match.group(2).strip()
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                parser_for(path).parse_args(shlex.split(rest))
        except (SystemExit, AssertionError, AttributeError):
            faults.append("command in BRIDGE-TROUBLE.md has a bad flag or subcommand: %s" % line)
    hub = (root / "scripts" / "playtest" / "studio_hub.py").read_text(encoding="utf-8")
    bridge = (root / "scripts" / "playtest" / "mcp_http_bridge.py").read_text(encoding="utf-8")
    if 'server_version = "StudioHub/1.0"' not in hub or "StudioHub/1.0" not in text:
        faults.append("BRIDGE-TROUBLE.md does not match the hub version StudioHub/1.0")
    if 'server_version = "StudioMCPBridge/1.0"' not in bridge or "StudioMCPBridge/1.0" not in text:
        faults.append("BRIDGE-TROUBLE.md does not match the bridge version StudioMCPBridge/1.0")
    return faults


class BridgeDoc(unittest.TestCase):
    def test_every_bridge_doc_command_and_path_exists(self) -> None:
        text = DOC.read_text(encoding="utf-8")
        self.assertEqual([], doc_faults(text), "\n".join(doc_faults(text)))
        self.assertIn('{"ok": true, "hub": true, "count": 0, "sessions": []}', text)
        self.assertTrue(any("studio_hub.py hub" in line for line in command_lines(text)))
        self.assertTrue(any("studio_hub.py start" in line for line in command_lines(text)))
        self.assertTrue(any("studio_hub.py sessions" in line for line in command_lines(text)))


if __name__ == "__main__":
    unittest.main()
