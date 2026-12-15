"""Guard: every `.luau` file under `projects/hidden-gems-beta/src` must parse.

A table key cannot be a reserved Luau word. The feel pass wrote `pose = { in = 0.18 }` in
`shared/MovePose.luau`; the module would not load and the rig would have broken, but every Python
test stayed green. This test runs the real Luau parser (`luau-analyze` if present, else
`luau-lsp`) over every `.luau` file under `projects/hidden-gems-beta/src` and fails with the file
and line of each `SyntaxError`.

`.luau` files outside `src` are parsed too, but a reject there is only reported as a count; it
does not fail the suite. If neither parser is installed, every test here skips with a named
reason so the rest of the suite still runs.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
TOOLS = ROOT / ".tools"

EXCLUDED_PARTS = {".git", ".tools", "node_modules", "__pycache__"}
SKIP_REASON = (
    "no Luau parser (luau-analyze or luau-lsp) installed; "
    "run bash scripts/setup_tools.sh luau"
)
RESERVED_HINT = (
    "`in`, `end`, `until`, `local`, `then` and `else` are reserved words in Luau and cannot be "
    "table keys; use a string key such as [\"in\"] = 0.18 instead."
)
# luau-analyze and luau-lsp print: path(line,col): SyntaxError: message
SYNTAX_RE = re.compile(
    r"^(?P<file>.+?)\((?P<line>\d+),(?P<col>\d+)\): (?P<kind>SyntaxError): (?P<message>.*)$"
)
PARSER_TIMEOUT = 180


def find_parser() -> tuple[str | None, Path | None]:
    """Prefer luau-analyze, then luau-lsp, on PATH or in the repo's .tools folder."""
    for name in ("luau-analyze", "luau-lsp"):
        found = shutil.which(name)
        if found and os.access(found, os.X_OK):
            return name, Path(found)
        local = TOOLS / name
        if local.is_file() and os.access(local, os.X_OK):
            return name, local
    return None, None


PARSER_NAME, PARSER = find_parser()


def luau_files(root: Path) -> list[Path]:
    """Every `.luau` file under `root`, minus tool, cache and git folders."""
    return sorted(
        path for path in root.rglob("*.luau")
        if not any(part in EXCLUDED_PARTS for part in path.parts)
    )


def display_path(name: str) -> str:
    """A repo-relative path when the parser named a file inside the repo, else the raw name."""
    path = Path(name)
    if not path.is_absolute():
        path = ROOT / path
    try:
        return str(path.resolve().relative_to(ROOT.resolve()))
    except (OSError, ValueError):
        return name


def parse_syntax_errors(output: str) -> list[dict]:
    """Only the parser's SyntaxError lines, with file, 1-based line and column, and message."""
    errors = []
    for line in output.splitlines():
        match = SYNTAX_RE.match(line.strip())
        if match:
            errors.append({
                "file": match.group("file"),
                "line": int(match.group("line")),
                "col": int(match.group("col")),
                "message": match.group("message"),
            })
    return errors


def format_error(error: dict) -> str:
    return "%s:%d:%d SyntaxError: %s" % (
        display_path(error["file"]), error["line"], error["col"], error["message"]
    )


def run_parser(paths: list[Path]) -> list[dict]:
    """Run the chosen parser over `paths` and return its SyntaxError diagnostics."""
    executable = str(PARSER)
    if PARSER_NAME == "luau-analyze":
        command = [executable, *[str(path) for path in paths]]
    else:
        command = [executable, "analyze", *[str(path) for path in paths]]
    run = subprocess.run(
        command, cwd=ROOT, capture_output=True, text=True, timeout=PARSER_TIMEOUT
    )
    output = (run.stdout or "") + "\n" + (run.stderr or "")
    # luau-analyze exits 1 for any diagnostic (type errors included), so only its
    # SyntaxError lines mean the file will not parse. Anything above 1 is a tool failure.
    if run.returncode not in (0, 1):
        raise RuntimeError(
            "%s exited with code %d for %d file(s): %s"
            % (PARSER_NAME, run.returncode, len(paths), output.strip()[:400])
        )
    return parse_syntax_errors(output)


class AllLuauParseTests(unittest.TestCase):
    @unittest.skipIf(PARSER is None, SKIP_REASON)
    def test_every_src_luau_file_parses(self) -> None:
        files = luau_files(SRC)
        self.assertGreater(len(files), 0, "no .luau files under %s" % SRC)
        errors = run_parser(files)
        print("[luau-parse] src scan: %d files checked with %s, %d syntax error(s)"
              % (len(files), PARSER_NAME, len(errors)))
        if errors:
            lines = "\n".join("  " + format_error(error) for error in errors)
            self.fail(
                "%d Luau file(s) will not parse under projects/hidden-gems-beta/src:\n%s\n%s"
                % (len(errors), lines, RESERVED_HINT)
            )

    @unittest.skipIf(PARSER is None, SKIP_REASON)
    def test_parser_catches_reserved_key_in_a_table(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "reserved_table_key.luau"
            bad.write_text("local t = { in = 0.18 }\nreturn t\n", encoding="utf-8")
            errors = run_parser([bad])
            result = format_error(errors[0]) if errors else "no syntax error reported"
            print("[luau-parse] proof `local t = { in = 0.18 }`: %s" % result)
            self.assertTrue(
                errors,
                "the real Luau parser did not report `local t = { in = 0.18 }` as a syntax "
                "error; " + RESERVED_HINT,
            )
            self.assertTrue(
                any(error["line"] == 1 for error in errors),
                "the syntax error must name line 1: %s. %s"
                % ("; ".join(format_error(error) for error in errors), RESERVED_HINT),
            )
            self.assertTrue(
                any("'in'" in error["message"] or " in" in error["message"] for error in errors),
                "the syntax error must name the reserved word `in`: %s. %s"
                % ("; ".join(format_error(error) for error in errors), RESERVED_HINT),
            )

    @unittest.skipIf(PARSER is None, SKIP_REASON)
    def test_outside_src_rejects_are_reported_not_failed(self) -> None:
        src_resolved = SRC.resolve()
        files = [
            path for path in luau_files(ROOT)
            if not path.resolve().is_relative_to(src_resolved)
        ]
        errors = run_parser(files) if files else []
        rejected = sorted({display_path(error["file"]) for error in errors})
        print("[luau-parse] outside src: %d rejected files of %d .luau files checked "
              "(reported only, not failed)" % (len(rejected), len(files)))
        if rejected:
            print("[luau-parse] outside src rejected: " + ", ".join(rejected[:10])
                  + (" ..." if len(rejected) > 10 else ""))


if __name__ == "__main__":
    unittest.main()
