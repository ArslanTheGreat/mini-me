"""The deploy doc must name only paths and commands that exist in this repo.

A fresh clone has only what git holds. `docs/DEPLOY.md` drifted before: it named `src/shared` instead of
`projects/hidden-gems-beta/src/shared`, said the wrong script count, and did not say how to build the place.
These tests read `docs/DEPLOY.md`, check every repo path it names, every command it shows, the folder mapping
against `default.project.json`, and that a wrong path fails with that exact path.
"""

from __future__ import annotations

import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOC = ROOT / "docs" / "DEPLOY.md"
sys.path.insert(0, str(ROOT / "scripts" / "test"))

import test_project_tree as tree_test  # noqa: E402

CODE_BLOCK = re.compile(r"```[a-z]*\n(.*?)```", re.DOTALL)
BACKTICK = re.compile(r"`([^`\n]+)`")
PLACE_ROOTS = ("ReplicatedStorage", "ServerScriptService", "StarterPlayer", "StarterPlayerScripts")
ENV_VARS = ("ROBLOX_MCP_BRIDGE_URL", "ROBLOX_MCP_BRIDGE_TOKEN")
KNOWN_EXT = (".py", ".md", ".luau", ".json", ".sh", ".rbxlx")


def command_lines(text: str) -> list[str]:
    """Every command shown: lines in fenced blocks, plus backticked commands like `bash ...`."""
    out = []
    for block in CODE_BLOCK.findall(text):
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        joined: list[str] = []
        for line in lines:
            if joined and joined[-1].endswith("\\"):
                joined[-1] = joined[-1][:-1].rstrip() + " " + line
            else:
                joined.append(line)
        out.extend(joined)
    for token in BACKTICK.findall(text):
        token = token.strip()
        if token.split(" ", 1)[0] in ("bash", "python3", "make", "mkdir"):
            out.append(token)
    return out


def path_tokens(text: str) -> list[str]:
    """Backticked repo paths: a slash or a known file extension, and not a place path or placeholder."""
    out = []
    for token in BACKTICK.findall(text):
        token = token.strip()
        if not token or " " in token or "<" in token or token.startswith("$"):
            continue
        if token.split(".", 1)[0] in PLACE_ROOTS or token.startswith(("ReplicatedStorage.", "ServerScriptService.",
                                                                   "StarterPlayer.")):
            continue
        if token.startswith("."):
            continue
        looks_like_file = token.endswith(KNOWN_EXT)
        looks_like_dir = "/" in token and not token.endswith("/")
        if looks_like_file or looks_like_dir:
            out.append(token)
    return out


def doc_faults(text: str, root: pathlib.Path = ROOT) -> list[str]:
    """Each repo path or command the doc names that does not exist, with the exact name."""
    faults: list[str] = []
    for token in path_tokens(text):
        if not (root / token).exists():
            faults.append("path named in DEPLOY.md does not exist in the repo: %s" % token)
    for line in command_lines(text):
        if line.startswith("cd "):
            continue  # a subshell that goes back to the repo root
        for m in re.finditer(r"\b(?:bash|python3)\s+([A-Za-z0-9_./-]+\.(?:sh|py))", line):
            script = m.group(1)
            if not (root / script).is_file():
                faults.append("command in DEPLOY.md runs a missing script: %s" % script)
    return faults


def mapping_rows(text: str) -> list[tuple[str, str]]:
    rows = []
    for line in text.splitlines():
        m = re.match(r"^\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|\s*$", line)
        if m and m.group(1).startswith("projects/"):
            rows.append((m.group(1), m.group(2)))
    return rows


class DeployDoc(unittest.TestCase):
    def setUp(self) -> None:
        self.text = DOC.read_text(encoding="utf-8")

    def test_every_path_named_in_the_doc_exists_in_the_repo(self) -> None:
        faults = doc_faults(self.text)
        self.assertEqual([], faults, "\n".join(faults))
        self.assertNotIn("`src/shared`", self.text, "repo folders need the full projects/... path")
        self.assertNotIn("`src/server`", self.text)
        self.assertNotIn("`src/client`", self.text)

    def test_every_command_named_in_the_doc_exists(self) -> None:
        lines = command_lines(self.text)
        self.assertGreaterEqual(len(lines), 5, "the doc must show the build and deploy commands")
        self.assertTrue(any("setup_tools.sh rojo" in line for line in lines))
        self.assertTrue(any(".tools/rojo build default.project.json" in line for line in lines))
        for action in ("list", "push", "check"):
            self.assertTrue(any(re.search(r"tools/deploy\.py\s+%s\b" % action, line) for line in lines),
                            "DEPLOY.md does not show the deploy.py %s command" % action)
        deploy_src = (ROOT / "tools" / "deploy.py").read_text(encoding="utf-8")
        for action in ("list", "push", "check"):
            self.assertRegex(deploy_src, r'action == "%s"' % action,
                             "tools/deploy.py does not handle the %s command" % action)
        setup = (ROOT / "scripts" / "setup_tools.sh").read_text(encoding="utf-8")
        self.assertIn("rojo)", setup, "scripts/setup_tools.sh does not accept the rojo argument")

    def test_the_mapping_table_matches_the_project_tree(self) -> None:
        rows = mapping_rows(self.text)
        self.assertEqual(3, len(rows), "DEPLOY.md must map shared, server and client")
        tree = tree_test.project_tree()
        for repo_folder, place_folder in rows:
            with self.subTest(repo_folder=repo_folder):
                self.assertTrue((ROOT / repo_folder).is_dir(), "missing repo folder %s" % repo_folder)
                self.assertIn(tuple(place_folder.split(".")), tree,
                              "%s is not a folder the project file builds" % place_folder)
        deploy_src = (ROOT / "tools" / "deploy.py").read_text(encoding="utf-8")
        for _repo_folder, place_folder in rows:
            self.assertIn('"%s"' % place_folder, deploy_src,
                          "tools/deploy.py does not map to %s" % place_folder)

    def test_the_steps_are_numbered_and_complete(self) -> None:
        numbers = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", self.text, re.MULTILINE)]
        self.assertEqual(list(range(1, len(numbers) + 1)), numbers, "steps must be numbered 1..N in order")
        self.assertGreaterEqual(len(numbers), 6)

    def test_env_vars_named_in_the_doc_are_the_ones_the_tool_reads(self) -> None:
        deploy_src = (ROOT / "tools" / "deploy.py").read_text(encoding="utf-8")
        for name in ENV_VARS:
            self.assertIn("`%s`" % name, self.text, "DEPLOY.md must name %s" % name)
            self.assertIn('os.environ["%s"]' % name, deploy_src if name != "ROBLOX_MCP_BRIDGE_TOKEN"
                          else deploy_src)

    def test_a_missing_path_or_command_fails_with_its_exact_name(self) -> None:
        bad = ("```\npython3 tools/ghost_tool.py list\n```\n"
               "Run `tools/ghost_tool.py` from `projects/hidden-gems-beta/src/ghost.luau`.\n")
        faults = doc_faults(bad)
        self.assertTrue(any("tools/ghost_tool.py" in line for line in faults), faults)
        self.assertTrue(any("projects/hidden-gems-beta/src/ghost.luau" in line for line in faults), faults)


if __name__ == "__main__":
    unittest.main()
