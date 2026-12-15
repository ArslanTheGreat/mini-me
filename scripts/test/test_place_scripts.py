"""place_scripts.py: extract scripts from an .rbxlx and compare them with a repo src tree.

Uses a small hand-written .rbxlx fixture holding three scripts, one in each service folder the repo
maps to. Checks extraction, manifest hashes, a clean diff, one changed line, place-only and repo-only
entries, and the plain refusal of a binary .rbxl file.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
TOOL = ROOT / "scripts" / "place_scripts.py"

GREETER = 'local M = {}\n\nfunction M.greet(name)\n\treturn "hi " .. name .. " & <you>"\nend\n\nreturn M\n'
TICKER = "local n = 0\nwhile true do\n\tn += 1\n\ttask.wait(1)\nend\n"
HUD = 'local label = "Shards: 0"\nreturn label\n'

FIXTURE = """<?xml version="1.0" encoding="utf-8"?>
<roblox version="4">
  <Item class="ReplicatedStorage">
    <Properties><string name="Name">ReplicatedStorage</string></Properties>
    <Item class="Folder">
      <Properties><string name="Name">Shared</string></Properties>
      <Item class="ModuleScript">
        <Properties>
          <string name="Name">Greeter</string>
          <string name="Source"><![CDATA[%s]]></string>
        </Properties>
      </Item>
    </Item>
  </Item>
  <Item class="ServerScriptService">
    <Properties><string name="Name">ServerScriptService</string></Properties>
    <Item class="Folder">
      <Properties><string name="Name">BetaServer</string></Properties>
      <Item class="Script">
        <Properties>
          <string name="Name">Ticker</string>
          <ProtectedString name="Source">%s</ProtectedString>
        </Properties>
      </Item>
    </Item>
  </Item>
  <Item class="StarterPlayer">
    <Properties><string name="Name">StarterPlayer</string></Properties>
    <Item class="StarterPlayerScripts">
      <Properties><string name="Name">StarterPlayerScripts</string></Properties>
      <Item class="Folder">
        <Properties><string name="Name">BetaClient</string></Properties>
        <Item class="LocalScript">
          <Properties>
            <string name="Name">Hud</string>
            <string name="Source">%s</string>
          </Properties>
        </Item>
      </Item>
    </Item>
  </Item>
</roblox>
""" % (GREETER, TICKER.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"),
       HUD.replace("&", "&amp;"))


def run_tool(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, text=True)


class PlaceScriptsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        self.place = self.root / "place.rbxlx"
        self.place.write_text(FIXTURE, encoding="utf-8")
        self.src = self.root / "src"
        (self.src / "shared").mkdir(parents=True)
        (self.src / "server").mkdir(parents=True)
        (self.src / "client").mkdir(parents=True)
        (self.src / "shared" / "Greeter.luau").write_text(GREETER, encoding="utf-8")
        (self.src / "server" / "Ticker.luau").write_text(TICKER, encoding="utf-8")
        (self.src / "client" / "Hud.luau").write_text(HUD, encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_extract_writes_three_luau_files_at_their_place_paths(self) -> None:
        out = self.root / "out"
        done = run_tool("extract", "--place", str(self.place), "--out", str(out))
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual(GREETER, (out / "ReplicatedStorage" / "Shared" / "Greeter.luau").read_text(encoding="utf-8"))
        self.assertEqual(TICKER, (out / "ServerScriptService" / "BetaServer" / "Ticker.luau").read_text(encoding="utf-8"))
        self.assertEqual(HUD, (out / "StarterPlayer" / "StarterPlayerScripts" / "BetaClient" / "Hud.luau").read_text(encoding="utf-8"))
        written = sorted(p.relative_to(out).as_posix() for p in out.rglob("*.luau"))
        self.assertEqual(3, len(written), written)

    def test_manifest_maps_place_path_to_sha256(self) -> None:
        out = self.root / "out"
        done = run_tool("extract", "--place", str(self.place), "--out", str(out))
        self.assertEqual(0, done.returncode, done.stderr)
        manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
        expected = {
            "ReplicatedStorage.Shared.Greeter": hashlib.sha256(GREETER.encode("utf-8")).hexdigest(),
            "ServerScriptService.BetaServer.Ticker": hashlib.sha256(TICKER.encode("utf-8")).hexdigest(),
            "StarterPlayer.StarterPlayerScripts.BetaClient.Hud": hashlib.sha256(HUD.encode("utf-8")).hexdigest(),
        }
        self.assertEqual(expected, manifest)
        self.assertEqual(3, len(manifest))

    def test_diff_against_a_matching_tree_reads_clean(self) -> None:
        done = run_tool("diff", "--place", str(self.place), "--src", str(self.src))
        self.assertEqual(0, done.returncode, done.stdout + done.stderr)
        lines = [line for line in done.stdout.splitlines() if line.strip()]
        script_lines = [line for line in lines if line.startswith("same")]
        self.assertEqual(3, len(script_lines), done.stdout)
        self.assertEqual(len(script_lines) + 1, len(lines), done.stdout)
        self.assertIn("3 scripts: 3 same, 0 differs, 0 place only, 0 repo only", lines[-1])

    def test_one_changed_line_reads_differs_with_the_right_line(self) -> None:
        ticker = self.src / "server" / "Ticker.luau"
        ticker.write_text(TICKER.replace("n += 1", "n += 2"), encoding="utf-8")
        done = run_tool("diff", "--place", str(self.place), "--src", str(self.src))
        self.assertEqual(1, done.returncode, done.stdout + done.stderr)
        diff_lines = [line for line in done.stdout.splitlines() if line.startswith("differs")]
        self.assertEqual(1, len(diff_lines), done.stdout)
        line = diff_lines[0]
        self.assertIn("ServerScriptService.BetaServer.Ticker", line)
        self.assertIn("line 3", line)
        self.assertIn("n += 1", line)
        self.assertIn("n += 2", line)
        self.assertEqual(2, sum(1 for row in done.stdout.splitlines() if row.startswith("same")))

    def test_place_only_and_repo_only_are_named(self) -> None:
        (self.src / "shared" / "Extra.luau").write_text("return 1\n", encoding="utf-8")
        extra_place = self.root / "extra.rbxlx"
        extra_item = ('  <Item class="ReplicatedStorage"><Properties><string name="Name">ReplicatedStorage</string></Properties>'
                      '<Item class="Folder"><Properties><string name="Name">Shared</string></Properties>'
                      '<Item class="ModuleScript"><Properties><string name="Name">Old</string>'
                      '<string name="Source">return 2</string></Properties></Item>'
                      '</Item></Item>')
        extra_place.write_text(FIXTURE.replace("</roblox>", extra_item + "\n</roblox>"), encoding="utf-8")
        done = run_tool("diff", "--place", str(extra_place), "--src", str(self.src))
        self.assertEqual(1, done.returncode, done.stdout + done.stderr)
        self.assertIn("place only ReplicatedStorage.Shared.Old", done.stdout)
        self.assertIn("repo only  ReplicatedStorage.Shared.Extra", done.stdout)

    def test_binary_rbxl_is_refused_plainly(self) -> None:
        binary = self.root / "place.rbxl"
        binary.write_bytes(b"<roblox!\x89\xff\r\n\x1a\n" + b"\x00" * 32)
        done = run_tool("extract", "--place", str(binary), "--out", str(self.root / "out"))
        self.assertNotEqual(0, done.returncode)
        self.assertIn("only XML place files (.rbxlx) are supported", done.stderr)
        self.assertIn("binary .rbxl", done.stderr)
        help_text = run_tool("--help").stdout
        self.assertIn("Only XML .rbxlx is supported", help_text)


if __name__ == "__main__":
    unittest.main()
