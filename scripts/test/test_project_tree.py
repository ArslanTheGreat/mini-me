"""The Rojo project tree and the names the code looks up must agree.

`default.project.json` named `ServerScriptService.Server` while the code, the probes and
`docs/DEPLOY.md` use `ServerScriptService.BetaServer` - a real deploy bug. This test builds the tree
from `default.project.json` (stdlib only, no rojo needed), reads the names the code looks up with
`WaitForChild` / `FindFirstChild` from the services, the two shared folders and `script.Parent`, and
fails with the exact missing name.
"""

from __future__ import annotations

import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems-beta"
SRC = PROJECT / "src"
PROJECT_JSON = PROJECT / "default.project.json"

# Names a file may look up without the project tree holding them:
# folders and remotes the server makes at boot (`.Name = "X"` or an ALL-CAPS constant in the code),
# ToolMeshes, which Pickaxe.luau:13 says is placed once by hand in ReplicatedStorage, the
# proof-only NumberValues HG_TuckHold, HG_PhaseHold and HG_Drive placed by hand for a still,
# HG_Beta_PlaceInfo, placed by hand in ReplicatedStorage of the live-only Hollow Lanterns and
# Lost Meridian places (docs/W02-W03-INVENTORY.md); default.project.json does not build it, and
# ServerGuard.luau reads it with FindFirstChild and tolerates its absence in the BETA tree; and
# OreRevamp, the live-only ServerScriptService ModuleScript read by PhysicalMining's ore-node
# branch added in b8d5b427 (Round 12 source sync; the module itself was not synced and the lookup
# uses FindFirstChild and tolerates its absence).
HAND_PLACED = {"ToolMeshes", "HG_TuckHold", "HG_PhaseHold", "HG_Drive", "HG_Beta_PlaceInfo", "OreRevamp"}

# A service root, or a local name that stands for a folder in the tree.
BASES = {
    "ReplicatedStorage": ("ReplicatedStorage",),
    "ServerScriptService": ("ServerScriptService",),
    "StarterPlayer": ("StarterPlayer",),
    "Shared": ("ReplicatedStorage", "Shared"),
    "BetaServer": ("ServerScriptService", "BetaServer"),
}
CHAIN = re.compile(
    r"(?:game:GetService\(\s*[\"'](\w+)[\"']\s*\)|\b(ReplicatedStorage|ServerScriptService|StarterPlayer|Shared|BetaServer))"
    r"((?:\s*:\s*(?:WaitForChild|FindFirstChild)\(\s*[\"']([^\"']+)[\"']\s*\))+)")
STEP = re.compile(r":\s*(?:WaitForChild|FindFirstChild)\(\s*[\"']([^\"']+)[\"']\s*\)")
SIBLING = re.compile(r"require\(\s*script\.Parent:WaitForChild\(\s*[\"']([^\"']+)[\"']\s*\)\s*\)")
MADE_NAME = re.compile(
    r"\b[\w.]*(?:[A-Z][A-Z0-9_]*|[A-Za-z]*Name)\s*=\s*[\"']([A-Z][A-Za-z0-9_]*)[\"']")


def sources(folder: pathlib.Path = SRC) -> dict[str, str]:
    return {str(path.relative_to(folder)).replace("\\", "/"): path.read_text(encoding="utf-8")
            for path in sorted(folder.rglob("*.luau"))}


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def project_tree(project_path: pathlib.Path = PROJECT_JSON) -> set[tuple[str, ...]]:
    """Every instance path the project builds, from the DataModel down; `$path` folders expanded."""
    data = json.loads(project_path.read_text(encoding="utf-8"))
    project_dir = project_path.parent
    skip_spec = "**/*.spec.luau" in data.get("globIgnorePaths", [])
    paths: set[tuple[str, ...]] = set()

    def walk(node: dict, prefix: tuple[str, ...]) -> None:
        for key, value in node.items():
            if key.startswith("$"):
                continue
            here = prefix + (key,)
            paths.add(here)
            if not isinstance(value, dict):
                continue
            if "$path" in value:
                folder = project_dir / value["$path"]
                for file in sorted(folder.rglob("*.luau")):
                    if skip_spec and file.name.endswith(".spec.luau"):
                        continue
                    parts = file.relative_to(folder).with_suffix("").parts
                    for i in range(1, len(parts)):
                        paths.add(here + parts[:i])
                    paths.add(here + parts)
            walk(value, here)

    walk(data.get("tree", {}), ())
    return paths


def looked_up(files: dict[str, str]) -> list[tuple[tuple[str, ...], str]]:
    """Every (path, file) the code looks up on a service root or a named folder."""
    found = []
    for name, text in files.items():
        for m in CHAIN.finditer(code(text)):
            base = BASES.get(m.group(1) or m.group(2), (m.group(1) or m.group(2),))
            path = base
            for step in STEP.findall(m.group(3)):
                path = path + (step,)
                found.append((path, name))
    return found


def made_names(files: dict[str, str]) -> set[str]:
    """Names the code itself makes at run time: `.Name = "X"`, or an ALL-CAPS string constant."""
    out = set()
    for text in files.values():
        out.update(MADE_NAME.findall(code(text)))
    return out


def project_faults(files: dict[str, str], tree: set[tuple[str, ...]]) -> list[str]:
    """One line per looked-up name the tree does not hold, naming the missing name and the file."""
    runtime = made_names(files) | HAND_PLACED
    found = []
    seen = set()
    for path, name in looked_up(files):
        if path in tree or path[-1] in runtime:
            continue
        key = (".".join(path), name)
        if key in seen:
            continue
        seen.add(key)
        found.append("'%s' is looked up by %s but the built tree has no %s - name drift between "
                     "default.project.json and the code" % (path[-1], name, ".".join(path)))
    for name, text in files.items():
        folder = name.rsplit("/", 1)[0] if "/" in name else ""
        stems = {n.rsplit("/", 1)[-1].rsplit(".", 1)[0] for n in files
                 if (n.rsplit("/", 1)[0] if "/" in n else "") == folder}
        for want in SIBLING.findall(code(text)):
            if want not in stems:
                found.append("'%s' is required by %s through script.Parent:WaitForChild, but no "
                             "module sits beside it in src/%s" % (want, name, folder or "."))
    return found


class ProjectTree(unittest.TestCase):
    def setUp(self) -> None:
        self.files = sources(SRC)
        self.tree = project_tree()

    def test_the_tree_has_the_three_deploy_folders(self) -> None:
        for path in (("ReplicatedStorage", "Shared"), ("ServerScriptService", "BetaServer"),
                     ("StarterPlayer", "StarterPlayerScripts", "BetaClient"),
                     ("ServerScriptService", "BetaServer", "Save"),
                     ("ReplicatedStorage", "Shared", "Config"),
                     ("StarterPlayer", "StarterPlayerScripts", "BetaClient", "MovePoseRunner")):
            self.assertIn(path, self.tree, "default.project.json does not build %s" % ".".join(path))

    def test_every_name_the_code_looks_up_is_in_the_tree(self) -> None:
        found = project_faults(self.files, self.tree)
        self.assertEqual([], found, "\n".join(found))

    def test_a_missing_name_fails_with_the_exact_name(self) -> None:
        files = {"client/Probe.luau":
                 'local ghost = ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Gohst")\n'}
        found = project_faults(files, self.tree)
        self.assertEqual(1, len(found), found)
        self.assertIn("Gohst", found[0])
        self.assertIn("ReplicatedStorage.Shared.Gohst", found[0])
        self.assertIn("client/Probe.luau", found[0])

    def test_a_renamed_service_folder_fails_with_the_old_name(self) -> None:
        files = {"shared/Landing.luau":
                 'return require(game:GetService("ServerScriptService"):WaitForChild("BetaServer"):WaitForChild("Save"))\n'}
        old_tree = {p for p in self.tree if "BetaServer" not in p}
        found = project_faults(files, old_tree)
        self.assertTrue(any("BetaServer" in line for line in found), found)

    def test_a_missing_sibling_module_fails(self) -> None:
        files = {"client/A.luau": 'local b = require(script.Parent:WaitForChild("Ghost"))\n'}
        found = project_faults(files, self.tree)
        self.assertEqual(1, len(found), found)
        self.assertIn("Ghost", found[0])

    def test_runtime_made_and_hand_placed_folders_are_allowed(self) -> None:
        files = {
            "server/Save.luau": 'folder.Name = "BetaClient"\n',
            "shared/Pickaxe.luau": 'local folder = ReplicatedStorage:FindFirstChild("ToolMeshes")\n'
                                   'local c = ReplicatedStorage:WaitForChild("BetaClient")\n',
        }
        self.assertEqual([], project_faults(files, self.tree))


if __name__ == "__main__":
    unittest.main()
