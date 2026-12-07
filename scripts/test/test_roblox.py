"""Roblox production toolchain: scaffold, artifact materialization, build, type check."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import roblox  # noqa: E402

SETUP = "run `bash scripts/setup_tools.sh`"


def skip_without(tool: str):
    return unittest.skipUnless(roblox.available(tool), f"{tool} not installed; {SETUP}")


class ScaffoldTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def test_scaffold_copies_the_template_and_renames_the_project(self) -> None:
        project = roblox.scaffold(self.base / "game", "Hidden Gems")
        for relative in (
            "default.project.json",
            "selene.toml",
            ".luaurc",
            "README.md",
            "src/shared/Mining.luau",
            "src/server/Main.server.luau",
            "src/client/Main.client.luau",
            "tests/Mining.spec.luau",
        ):
            self.assertTrue((project / relative).is_file(), relative)
        manifest = (project / "default.project.json").read_text(encoding="utf-8")
        self.assertIn('"name": "Hidden Gems"', manifest)
        self.assertEqual(manifest.count("roblox-prototype"), 0)

    def test_scaffold_refuses_a_used_destination(self) -> None:
        project = roblox.scaffold(self.base / "game", "First")
        with self.assertRaises(roblox.ArtifactError) as ctx:
            roblox.scaffold(project, "Second")
        self.assertIn("not an empty directory", str(ctx.exception))
        self.assertIn('"name": "First"', (project / "default.project.json").read_text())

    def test_scaffold_requires_a_name(self) -> None:
        with self.assertRaises(roblox.ArtifactError):
            roblox.scaffold(self.base / "game", "   ")


class MaterializeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.project = roblox.scaffold(self.base / "game", "Materialize")

    def artifact(self, *blocks: tuple[str, str]) -> str:
        body = "# worker output\n\nprose\n\n"
        for path, code in blocks:
            body += f"```luau\n-- file: {path}\n{code}\n```\n\n"
        return body

    def test_writes_each_marked_block_and_creates_directories(self) -> None:
        text = self.artifact(
            ("src/shared/Economy.luau", "return { coins = 0 }"),
            ("src/server/Deep/Nested.server.luau", "print('deep')"),
        )
        written = roblox.materialize(text, self.project)
        self.assertEqual([p.name for p in written], ["Nested.server.luau", "Economy.luau"])
        self.assertEqual(
            (self.project / "src/shared/Economy.luau").read_text(encoding="utf-8"),
            "return { coins = 0 }\n",
        )
        self.assertTrue((self.project / "src/server/Deep/Nested.server.luau").is_file())

    def test_lua_fence_is_accepted_and_unmarked_blocks_are_skipped(self) -> None:
        text = (
            "```luau\nprint('illustrative only')\n```\n\n"
            "```lua\n-- file: src/shared/Fence.luau\nreturn 1\n```\n"
        )
        written = roblox.materialize(text, self.project)
        self.assertEqual([p.name for p in written], ["Fence.luau"])

    def test_no_marked_blocks_is_an_error(self) -> None:
        with self.assertRaises(roblox.ArtifactError) as ctx:
            roblox.materialize("```luau\nprint('nothing')\n```\n", self.project)
        self.assertIn("no `-- file:", str(ctx.exception))

    def test_rejects_path_traversal(self) -> None:
        with self.assertRaises(roblox.ArtifactError) as ctx:
            roblox.materialize(self.artifact(("../escape.luau", "return 1")), self.project)
        self.assertIn("path traversal", str(ctx.exception))
        self.assertFalse((self.base / "escape.luau").exists())

    def test_rejects_absolute_path(self) -> None:
        with self.assertRaises(roblox.ArtifactError) as ctx:
            roblox.materialize(self.artifact(("/tmp/escape.luau", "return 1")), self.project)
        self.assertIn("absolute path", str(ctx.exception))

    def test_rejects_backslashes(self) -> None:
        with self.assertRaises(roblox.ArtifactError):
            roblox.materialize(
                self.artifact(("src\\\\shared\\\\Win.luau", "return 1")), self.project
            )

    def test_rejects_non_luau_targets(self) -> None:
        with self.assertRaises(roblox.ArtifactError) as ctx:
            roblox.materialize(self.artifact(("src/shared/notes.md", "# hi")), self.project)
        self.assertIn("only .luau", str(ctx.exception))

    def test_rejects_duplicate_targets(self) -> None:
        text = self.artifact(
            ("src/shared/Same.luau", "return 1"), ("src/shared/Same.luau", "return 2")
        )
        with self.assertRaises(roblox.ArtifactError) as ctx:
            roblox.materialize(text, self.project)
        self.assertIn("duplicate target", str(ctx.exception))

    def test_a_bad_block_writes_nothing(self) -> None:
        text = self.artifact(
            ("src/shared/Good.luau", "return 1"), ("../Bad.luau", "return 2")
        )
        with self.assertRaises(roblox.ArtifactError):
            roblox.materialize(text, self.project)
        self.assertFalse((self.project / "src/shared/Good.luau").exists())

    def test_missing_project_is_refused(self) -> None:
        with self.assertRaises(roblox.ArtifactError):
            roblox.materialize(self.artifact(("src/shared/A.luau", "return 1")), self.base / "nope")


class ToolTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.project = roblox.scaffold(self.base / "game", "Tools")

    def test_missing_tool_raises_with_the_setup_hint(self) -> None:
        with self.assertRaises(roblox.ToolMissing) as ctx:
            roblox.locate("definitely-not-a-real-tool")
        self.assertIn("setup_tools.sh", str(ctx.exception))
        self.assertFalse(roblox.available("definitely-not-a-real-tool"))

    def test_building_a_non_project_is_refused(self) -> None:
        with self.assertRaises(roblox.ArtifactError):
            roblox.rojo_build(self.base)

    @skip_without("rojo")
    def test_rojo_builds_a_place_file(self) -> None:
        result = roblox.rojo_build(self.project)
        self.assertTrue(result.ok, result.detail())
        self.assertIsNotNone(result.output)
        self.assertTrue(result.output.exists())
        self.assertGreater(result.output.stat().st_size, 1000)
        self.assertEqual(result.output.suffix, ".rbxlx")

    @skip_without("rojo")
    def test_rojo_honours_an_explicit_output_path(self) -> None:
        target = self.base / "out" / "custom.rbxlx"
        result = roblox.rojo_build(self.project, target)
        self.assertTrue(result.ok, result.detail())
        self.assertTrue(target.is_file())

    @skip_without("luau-analyze")
    def test_type_check_passes_on_pure_modules(self) -> None:
        result = roblox.luau_analyze(self.project)
        self.assertTrue(result.ok, result.detail())

    @skip_without("luau")
    def test_headless_spec_runs(self) -> None:
        results = roblox.luau_test(self.project)
        self.assertEqual(len(results), 1)
        self.assertTrue(results[0].ok, results[0].detail())
        self.assertIn("0 checks failed", results[0].stdout)

    @skip_without("selene")
    def test_selene_wrapper_returns_a_structured_result(self) -> None:
        # selene 0.33.0 cannot load its Roblox std on this host, so the run may fail;
        # the wrapper must still return a result rather than raise or crash.
        result = roblox.selene_check(self.project)
        self.assertEqual(result.tool, "selene")
        self.assertEqual(result.command[1], "check")

    @skip_without("rojo")
    def test_verify_reports_all_checks(self) -> None:
        verification = roblox.verify(self.project, lint=roblox.available("luau-analyze"),
                                     test=roblox.available("luau"))
        self.assertTrue(verification.ok, [r.detail() for r in verification.failures()])
        self.assertGreaterEqual(len(verification.results), 1)


class CliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def run_cli(self, *args: str, stdin: str | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts/roblox_build.py"), *args],
            capture_output=True,
            text=True,
            cwd=ROOT,
            input=stdin,
            timeout=180,
        )

    def test_scaffold_command(self) -> None:
        dest = self.base / "cli-game"
        proc = self.run_cli("scaffold", "--dest", str(dest), "--name", "CLI Game")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue((dest / "default.project.json").is_file())

    def test_materialize_from_stdin(self) -> None:
        dest = self.base / "stdin-game"
        self.run_cli("scaffold", "--dest", str(dest), "--name", "Stdin")
        artifact = "```luau\n-- file: src/shared/FromStdin.luau\nreturn 42\n```\n"
        proc = self.run_cli("materialize", "--project", str(dest), "--artifact", "-", stdin=artifact)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue((dest / "src/shared/FromStdin.luau").is_file())

    def test_materialize_refusal_exits_3(self) -> None:
        dest = self.base / "refuse-game"
        self.run_cli("scaffold", "--dest", str(dest), "--name", "Refuse")
        proc = self.run_cli(
            "materialize",
            "--project",
            str(dest),
            "--artifact",
            "-",
            stdin="```luau\n-- file: ../escape.luau\nreturn 1\n```\n",
        )
        self.assertEqual(proc.returncode, 3)
        self.assertIn("refused", proc.stderr)

    def test_missing_artifact_exits_2(self) -> None:
        proc = self.run_cli(
            "materialize", "--project", str(self.base), "--artifact", str(self.base / "nope.md")
        )
        self.assertEqual(proc.returncode, 2)

    def test_build_on_a_non_project_exits_3(self) -> None:
        proc = self.run_cli("build", "--project", str(self.base))
        self.assertEqual(proc.returncode, 3)
        self.assertIn("refused", proc.stderr)


if __name__ == "__main__":
    unittest.main()
