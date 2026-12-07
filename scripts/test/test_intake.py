"""Document intake: text/docx/pdf extraction, initiative shape, refusal paths."""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
import zipfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import intake  # noqa: E402
import overnight  # noqa: E402

DOCX_XML = (
    "<?xml version='1.0' encoding='UTF-8'?>"
    "<w:document xmlns:w='http://schemas.openxmlformats.org/wordprocessingml/2006/main'>"
    "<w:body>{}</w:body></w:document>"
)


def make_docx(path: Path, paragraphs: list[str]) -> None:
    body = ""
    for paragraph in paragraphs:
        chunks = paragraph.split("\t")
        runs = ""
        for index, chunk in enumerate(chunks):
            if index:
                runs += "<w:tab/>"
            runs += f"<w:t xml:space='preserve'>{chunk}</w:t>"
        body += f"<w:p><w:r>{runs}</w:r></w:p>"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", DOCX_XML.format(body))


def make_pdf(path: Path, pages: list[str], *, compress: bool = False) -> None:
    out = bytearray(b"%PDF-1.4\n")
    for index, content in enumerate(pages, start=1):
        data = content.encode("latin-1")
        if compress:
            data = zlib.compress(data)
        out += f"{index} 0 obj\n<< /Length {len(data)} >>\nstream\n".encode()
        out += data + b"\nendstream\nendobj\n"
    out += b"trailer\n<< /Root 1 0 R >>\n%%EOF\n"
    path.write_bytes(bytes(out))


def page_text(*lines: str) -> str:
    operations = ["BT /F1 12 Tf 72 720 Td"]
    for index, line in enumerate(lines):
        if index:
            operations.append("0 -14 Td")
        operations.append(f"({line}) Tj")
    operations.append("ET")
    return " ".join(operations)


class IntakeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.out = self.base / "initiative.md"

    def run_cli(self, argv: list[str]) -> tuple[int, str, str]:
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = intake.main(argv)
        return code, stdout.getvalue(), stderr.getvalue()

    def write(self, name: str, content: str) -> Path:
        path = self.base / name
        path.write_text(content, encoding="utf-8")
        return path

    # --------------------------------------------------------------- text / md
    def test_markdown_keeps_structure_and_loads_as_an_initiative(self) -> None:
        source = self.write(
            "report.md",
            "# Hidden Gems\n\n## Core loop\n\nMine, discover, improve.\n\n- first\n- second\n",
        )
        code, stdout, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 0, stderr)
        self.assertIn("Hidden Gems", stdout)

        initiative = overnight.load_initiative(self.out)
        self.assertEqual(initiative.department, "roblox")
        self.assertEqual(initiative.budget_usd, 0.0)
        self.assertEqual(initiative.ad_credits, 0.0)
        self.assertIn("## Core loop", initiative.brief)
        self.assertIn("- second", initiative.brief)
        self.assertTrue(self.out.read_text(encoding="utf-8").startswith("---\ndepartment: roblox\n"))

    def test_text_file_title_comes_from_the_filename(self) -> None:
        source = self.write(
            "Quarterly Notes.txt",
            "Numbers moved up this quarter.\n\nMore detail is in the appendix below.\n",
        )
        code, stdout, _ = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 0)
        self.assertIn("Quarterly Notes", stdout)
        self.assertIn("More detail is in the appendix", overnight.load_initiative(self.out).brief)

    def test_title_override_and_slug_are_deterministic(self) -> None:
        source = self.write("notes.md", "Some body text that is long enough to be a brief.\n")
        code, stdout, _ = self.run_cli(
            [
                "doc",
                str(source),
                "--department",
                "roblox",
                "--title",
                "Hidden Gems",
                "--out",
                str(self.out),
            ]
        )
        self.assertEqual(code, 0)
        self.assertIn("title:      Hidden Gems", stdout)
        self.assertEqual(intake.slugify("Hidden Gems!"), "hidden-gems")

    # -------------------------------------------------------------------- docx
    def test_docx_keeps_paragraphs_and_tabs(self) -> None:
        source = self.base / "proposal.docx"
        make_docx(
            source,
            ["Hidden Gems", "Gemstones awaken as original gem girls.", "Tabbed\tvalue"],
        )
        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 0, stderr)

        brief = overnight.load_initiative(self.out).brief
        self.assertTrue(brief.startswith("Hidden Gems"))
        self.assertIn("\n\nGemstones awaken", brief)  # paragraph break preserved
        self.assertIn("Tabbed value", brief)

    def test_broken_docx_is_refused(self) -> None:
        source = self.base / "broken.docx"
        source.write_bytes(b"not a zip")
        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 2)
        self.assertIn("not a valid .docx", stderr)
        self.assertFalse(self.out.exists())

    # --------------------------------------------------------------------- pdf
    def test_pdf_with_uncompressed_text(self) -> None:
        source = self.base / "report.pdf"
        make_pdf(source, [page_text("Hidden Gems", "Mine. Discover. Build your team.")])
        code, stdout, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 0, stderr)
        self.assertIn("title:      Report", stdout)  # no heading in a PDF: filename wins
        brief = overnight.load_initiative(self.out).brief
        self.assertIn("Hidden Gems", brief)
        self.assertIn("Mine. Discover. Build your team.", brief)

    def test_pdf_with_flate_compressed_text(self) -> None:
        source = self.base / "compressed.pdf"
        make_pdf(
            source,
            [page_text("Hidden Gems", "Rare captains lead their own teams.")],
            compress=True,
        )
        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 0, stderr)
        self.assertIn("Rare captains", overnight.load_initiative(self.out).brief)

    def test_pdf_string_escapes_are_decoded(self) -> None:
        source = self.base / "escapes.pdf"
        make_pdf(
            source,
            [page_text(r"Mine \(and\) discover", "Mining is 100\045 server authoritative")],
        )
        code, _, _ = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 0)
        brief = overnight.load_initiative(self.out).brief
        self.assertIn("Mine (and) discover", brief)
        self.assertIn("Mining is 100% server authoritative", brief)

    def test_running_headers_are_stripped_but_page_bodies_kept(self) -> None:
        pages = [
            page_text("HIDDEN GEMS / PROPOSAL DRAFT | 1", "Emerald Valley teaches mining."),
            page_text("HIDDEN GEMS / PROPOSAL DRAFT | 2", "Crystal Caverns improves finds."),
            page_text("HIDDEN GEMS / PROPOSAL DRAFT | 3", "Ancient Mines unlock Captains."),
        ]
        source = self.base / "paged.pdf"
        make_pdf(source, pages)
        code, _, _ = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 0)
        brief = overnight.load_initiative(self.out).brief
        self.assertNotIn("PROPOSAL DRAFT", brief)
        for body in (
            "Emerald Valley teaches mining.",
            "Crystal Caverns improves finds.",
            "Ancient Mines unlock Captains.",
        ):
            self.assertIn(body, brief)

    def test_keep_furniture_leaves_headers_in(self) -> None:
        pages = [
            page_text("HIDDEN GEMS / PROPOSAL DRAFT | 1", "Emerald Valley teaches mining."),
            page_text("HIDDEN GEMS / PROPOSAL DRAFT | 2", "Crystal Caverns improves finds."),
            page_text("HIDDEN GEMS / PROPOSAL DRAFT | 3", "Ancient Mines unlock Captains."),
        ]
        source = self.base / "paged.pdf"
        make_pdf(source, pages)
        code, _, _ = self.run_cli(
            [
                "doc",
                str(source),
                "--department",
                "roblox",
                "--out",
                str(self.out),
                "--keep-furniture",
            ]
        )
        self.assertEqual(code, 0)
        self.assertIn("PROPOSAL DRAFT", overnight.load_initiative(self.out).brief)

    def test_pdf_without_text_fails_and_writes_nothing(self) -> None:
        source = self.base / "scan.pdf"
        out = bytearray(b"%PDF-1.4\n1 0 obj\n<< /Length 16 >>\nstream\n")
        out += b"\x00\x01\x02\x03image-bytes"
        out += b"\nendstream\nendobj\ntrailer\n<< >>\n%%EOF\n"
        source.write_bytes(bytes(out))
        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 2)
        self.assertIn("no extractable text", stderr)
        self.assertFalse(self.out.exists())

    # ---------------------------------------------------------------- refusals
    def test_unsupported_type_is_refused(self) -> None:
        source = self.base / "slides.pptx"
        source.write_bytes(b"not supported")
        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 2)
        self.assertIn("unsupported type", stderr)

    def test_binary_disguised_as_text_is_refused(self) -> None:
        source = self.base / "binary.txt"
        source.write_bytes(b"PK\x03\x04\x00\x00rubbish")
        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 2)
        self.assertIn("binary", stderr)

    def test_empty_document_is_refused(self) -> None:
        source = self.write("empty.md", "   \n\n   \n")
        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 2)
        self.assertIn("refusing to write", stderr)
        self.assertFalse(self.out.exists())

    def test_invalid_department_is_refused(self) -> None:
        source = self.write("notes.md", "Long enough body text for the brief.\n")
        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "Roblox Game", "--out", str(self.out)]
        )
        self.assertEqual(code, 2)
        self.assertIn("invalid department", stderr)

    def test_existing_initiative_is_not_overwritten_without_force(self) -> None:
        source = self.write("notes.md", "Long enough body text for the brief to be written.\n")
        self.out.write_text("keep me\n", encoding="utf-8")
        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 2)
        self.assertIn("--force", stderr)
        self.assertEqual(self.out.read_text(encoding="utf-8"), "keep me\n")

        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(self.out), "--force"]
        )
        self.assertEqual(code, 0, stderr)
        self.assertIn("Long enough body text", self.out.read_text(encoding="utf-8"))

    def test_parent_directories_are_created(self) -> None:
        source = self.write("notes.md", "Long enough body text for the brief to be written.\n")
        nested = self.base / "a" / "b" / "initiative.md"
        code, _, stderr = self.run_cli(
            ["doc", str(source), "--department", "roblox", "--out", str(nested)]
        )
        self.assertEqual(code, 0, stderr)
        self.assertTrue(nested.exists())

    def test_missing_file_is_refused(self) -> None:
        code, _, stderr = self.run_cli(
            ["doc", str(self.base / "nope.md"), "--department", "roblox", "--out", str(self.out)]
        )
        self.assertEqual(code, 2)
        self.assertIn("does not exist", stderr)

    # ------------------------------------------------------------- committed file
    def test_committed_hidden_gems_initiative_is_valid(self) -> None:
        path = ROOT / "initiatives" / "hidden-gems.md"
        self.assertTrue(path.exists(), "initiatives/hidden-gems.md must be committed")
        initiative = overnight.load_initiative(path)
        self.assertEqual(initiative.department, "roblox")
        self.assertGreater(len(initiative.brief), 3000)
        for expected in ("Hidden Gems", "Captain", "84.75", "Emerald Valley", "Steven Universe"):
            self.assertIn(expected, initiative.brief)


if __name__ == "__main__":
    unittest.main()
