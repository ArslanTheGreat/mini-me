#!/usr/bin/env python3
"""Document intake: turn a supplied report into an initiative file.

    python3 scripts/intake.py doc proposal.docx --department roblox
    python3 scripts/intake.py doc report.pdf --department roblox --title "Hidden Gems"

The output is the shape `overnight.py` reads: YAML-ish front matter with
`department`, `budget_usd`, `ad_credits`, then the brief. Structure is kept
(headings, tables, lists); nothing is summarised.

Formats, stdlib only:

* `.md` / `.txt` — read directly, structure preserved.
* `.docx` — unzip `word/document.xml`, keep paragraphs and tabs, strip markup.
* `.pdf` — a small extractor for ordinary text PDFs: FlateDecode streams plus the
  text-showing operators `Tj`, `TJ`, `'` and `"`. It does **not** decode embedded
  font CMaps, so a PDF that stores glyph indices rather than characters can come
  back garbled or empty. That is reported as an error; nothing is written.

Examples of the failure modes are covered in `scripts/test/test_intake.py`.

Exit codes: 0 written, 2 unreadable/unsupported source or would overwrite.
"""

from __future__ import annotations

import argparse
import html
import re
import sys
import zipfile
import zlib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INITIATIVE_DIR = ROOT / "initiatives"
SUPPORTED = (".md", ".markdown", ".txt", ".docx", ".pdf")
MIN_BRIEF_CHARS = 40

EXIT_OK = 0
EXIT_CONFIG = 2


class IntakeError(Exception):
    """The source cannot be turned into an initiative, with a reason to show."""


@dataclass
class Document:
    path: Path
    title: str
    body: str
    pages: int


# ------------------------------------------------------------------ text hygiene
def clean_text(text: str) -> str:
    """Normalise whitespace while keeping paragraph and line structure."""
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\u00a0", " ")
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]
    out: list[str] = []
    blank = False
    for line in lines:
        if line:
            out.append(line)
            blank = False
        elif not blank:
            out.append("")
            blank = True
    return "\n".join(out).strip()


def strip_page_furniture(pages: list[list[str]]) -> list[list[str]]:
    """Drop lines repeated on most pages (running headers, footers, page numbers).

    A line qualifies only when it is at least 12 characters long and appears, after
    mapping digits to `#`, on 60% of pages (minimum three). That keeps ordinary
    headings and lists, which do not repeat that often.
    """
    if len(pages) < 3:
        return pages
    threshold = max(3, -(-len(pages) * 6 // 10))  # ceil(0.6 * pages)
    seen: dict[str, int] = {}
    for page in pages:
        for key in {furniture_key(line) for line in page if len(line.strip()) >= 12}:
            seen[key] = seen.get(key, 0) + 1
    furniture = {key for key, count in seen.items() if count >= threshold}
    if not furniture:
        return pages
    return [
        [line for line in page if furniture_key(line) not in furniture or len(line.strip()) < 12]
        for page in pages
    ]


def furniture_key(line: str) -> str:
    return re.sub(r"\d+", "#", line.strip())


# ----------------------------------------------------------------------- plain
def extract_plain(path: Path) -> Document:
    data = path.read_bytes()
    if b"\x00" in data[:4096]:
        raise IntakeError(f"{path.name}: looks like a binary file, not text")
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        try:
            text = data.decode("cp1252")
        except UnicodeDecodeError as exc:
            raise IntakeError(f"{path.name}: not valid UTF-8 or cp1252 text") from exc
    body = clean_text(text)
    return Document(path=path, title=_heading_title(body) or _filename_title(path), body=body, pages=1)


# ------------------------------------------------------------------------ docx
def extract_docx(path: Path) -> Document:
    try:
        with zipfile.ZipFile(path) as archive:
            xml = archive.read("word/document.xml").decode("utf-8", "replace")
    except KeyError as exc:
        raise IntakeError(f"{path.name}: no word/document.xml; is this really a .docx?") from exc
    except zipfile.BadZipFile as exc:
        raise IntakeError(f"{path.name}: not a valid .docx archive") from exc
    except OSError as exc:
        raise IntakeError(f"{path.name}: cannot read: {exc}") from exc

    xml = re.sub(r"<w:tab[^>]*/>", "\t", xml)
    xml = re.sub(r"<w:br[^>]*/>", "\n", xml)
    xml = re.sub(r"</w:p>", "\n\n", xml)
    xml = re.sub(r"<[^>]+>", "", xml)
    body = clean_text(html.unescape(xml))
    return Document(path=path, title=_heading_title(body) or _filename_title(path), body=body, pages=1)


# ------------------------------------------------------------------------- pdf
_TEXT_OPERATORS = {"Tj", "'", '"', "TJ"}
_LINE_OPERATORS = {"T*", "TD", "ET", "BT"}


def extract_pdf(path: Path, *, strip_furniture: bool = True) -> Document:
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise IntakeError(f"{path.name}: cannot read: {exc}") from exc
    if not data.startswith(b"%PDF"):
        raise IntakeError(f"{path.name}: missing %PDF header")

    pages: list[list[str]] = []
    for body in _streams(data):
        content = _decode_stream(body)
        if content is None:
            continue
        if not any(marker in content for marker in ("BT", "Tj", "TJ", "Td")):
            continue  # fonts, images, metadata
        lines = _show_text(content)
        if lines:
            pages.append(lines)

    if not pages:
        raise IntakeError(
            f"{path.name}: no extractable text. Scanned pages and font-encoded PDFs "
            "are out of scope for the stdlib extractor; convert it to .docx or paste the text."
        )

    if strip_furniture:
        pages = strip_page_furniture(pages)
    body = clean_text("\n\n".join("\n".join(page) for page in pages))
    return Document(
        path=path,
        title=_heading_title(body) or _filename_title(path),
        body=body,
        pages=len(pages),
    )


def _streams(data: bytes):
    pattern = re.compile(rb"stream(?:\r\n|\n|\r)(.*?)(?:\r\n|\n|\r)?endstream", re.S)
    for match in pattern.finditer(data):
        yield match.group(1)


def _decode_stream(body: bytes) -> str | None:
    """Inflate when compressed, otherwise accept a raw content stream."""
    candidates: list[bytes] = []
    try:
        candidates.append(zlib.decompress(body))
    except zlib.error:
        try:
            candidates.append(zlib.decompressobj().decompress(body))
        except zlib.error:
            pass
    if b"BT" in body or b"Tj" in body or b"TJ" in body:
        candidates.append(body)
    for candidate in candidates:
        try:
            return candidate.decode("latin-1")
        except UnicodeDecodeError:
            continue
    return None


def _show_text(content: str) -> list[str]:
    """Pull shown strings out of a content stream, one output line per text line."""
    lines: list[str] = []
    current: list[str] = []
    pending: list[str] = []
    numbers: list[float] = []
    i, n = 0, len(content)

    def emit() -> None:
        text = "".join(pending)
        pending.clear()
        numbers.clear()
        if text:
            current.append(text)

    def newline() -> None:
        emit()
        line = "".join(current).strip()
        current.clear()
        if line:
            lines.append(line)

    while i < n:
        ch = content[i]
        if ch == "(":
            depth, j, buf = 1, i + 1, []
            while j < n:
                c = content[j]
                if c == "\\":
                    buf.append(content[j : j + 2])
                    j += 2
                    continue
                if c == "(":
                    depth += 1
                elif c == ")":
                    depth -= 1
                    if depth == 0:
                        j += 1
                        break
                buf.append(c)
                j += 1
            pending.append(_unescape("".join(buf)))
            i = j
            continue
        if ch == "<" and content[i : i + 2] != "<<":
            end = content.find(">", i)
            if end == -1:
                break
            pending.append(_from_hex(content[i + 1 : end]))
            i = end + 1
            continue
        if ch == "/":
            j = i + 1
            while j < n and content[j] not in " \t\r\n/[]()<>":
                j += 1
            i = j
            continue
        if ch == "<" and content[i : i + 2] == "<<":
            end = content.find(">>", i)
            i = n if end == -1 else end + 2
            continue
        if ch.isdigit() or ch in "+-.":
            j = i
            while j < n and (content[j].isdigit() or content[j] in "+-."):
                j += 1
            token = content[i:j]
            try:
                numbers.append(float(token))
                numbers[:] = numbers[-2:]
            except ValueError:
                pass
            i = j
            continue
        if ch.isalpha() or ch in "*'\"":
            j = i
            while j < n and (content[j].isalnum() or content[j] in "*'\""):
                j += 1
            word = content[i:j]
            if word in _TEXT_OPERATORS:
                if word in {"'", '"'}:
                    newline()
                emit()
            elif word in _LINE_OPERATORS:
                newline()
            elif word in {"Td", "Tm"}:
                if word == "Tm":
                    newline()
                elif len(numbers) >= 2 and abs(numbers[-1]) > 0.1:
                    newline()
                else:
                    pending.append(" ")
            i = j
            continue
        i += 1

    newline()
    return lines


def _unescape(raw: str) -> str:
    out: list[str] = []
    i = 0
    escapes = {"n": "\n", "r": "\r", "t": "\t", "b": "\b", "f": "\f", "\\": "\\", "(": "(", ")": ")"}
    while i < len(raw):
        ch = raw[i]
        if ch != "\\" or i + 1 >= len(raw):
            out.append(ch)
            i += 1
            continue
        nxt = raw[i + 1]
        if nxt in escapes:
            out.append(escapes[nxt])
            i += 2
        elif nxt in "\r\n":
            i += 2
        elif nxt.isdigit():
            digits = raw[i + 1 : i + 4]
            octal = re.match(r"[0-7]{1,3}", digits)
            if octal:
                out.append(chr(int(octal.group(0), 8) & 0xFF))
                i += 1 + len(octal.group(0))
            else:
                out.append(nxt)
                i += 2
        else:
            out.append(nxt)
            i += 2
    return "".join(out)


def _from_hex(raw: str) -> str:
    cleaned = re.sub(r"\s+", "", raw)
    if len(cleaned) % 2:
        cleaned += "0"
    try:
        data = bytes.fromhex(cleaned)
    except ValueError:
        return ""
    # PDF hex strings are UTF-16BE when they start with a BOM, otherwise single bytes.
    if data[:2] == b"\xfe\xff":
        return data[2:].decode("utf-16-be", "replace")
    return data.decode("latin-1")


# ---------------------------------------------------------------------- titles
def _heading_title(body: str) -> str | None:
    for line in body.splitlines():
        match = re.match(r"^#{1,3}\s+(.+)$", line.strip())
        if match:
            return match.group(1).strip()
    return None


def _filename_title(path: Path) -> str:
    stem = re.sub(r"[_-]+", " ", path.stem).strip()
    return stem[:1].upper() + stem[1:] if stem else path.stem


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "initiative"


# ---------------------------------------------------------------------- writer
def extract(path: Path, *, strip_furniture: bool = True) -> Document:
    suffix = path.suffix.lower()
    if suffix not in SUPPORTED:
        raise IntakeError(
            f"{path.name}: unsupported type '{suffix or 'none'}'; use {', '.join(SUPPORTED)}"
        )
    if not path.exists():
        raise IntakeError(f"{path}: does not exist")
    if not path.is_file():
        raise IntakeError(f"{path}: is not a file")

    if suffix in (".md", ".markdown", ".txt"):
        return extract_plain(path)
    if suffix == ".docx":
        return extract_docx(path)
    return extract_pdf(path, strip_furniture=strip_furniture)


def build_initiative(department: str, body: str) -> str:
    department = department.strip().lower()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,31}", department):
        raise IntakeError(
            f"invalid department '{department}'; use a shield department name such as 'roblox'"
        )
    brief = clean_text(body)
    # A leading horizontal rule would be read as the front-matter delimiter.
    while brief.startswith(("---", "***", "___")):
        brief = brief.lstrip("-*_").lstrip()
    if len(brief) < MIN_BRIEF_CHARS:
        raise IntakeError(
            f"extracted text is only {len(brief)} characters; refusing to write an empty initiative"
        )
    return f"---\ndepartment: {department}\nbudget_usd: 0\nad_credits: 0\n---\n\n{brief}\n"


def write_initiative(path: Path, text: str, *, force: bool = False) -> Path:
    if path.exists() and not force:
        raise IntakeError(f"{path} already exists; pass --force to replace it")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


# ------------------------------------------------------------------------- CLI
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="intake", description="Turn a supplied report into an initiative file"
    )
    sub = parser.add_subparsers(dest="command", required=True)
    doc = sub.add_parser("doc", help="extract a document and write an initiative")
    doc.add_argument("path")
    doc.add_argument("--department", required=True, help="shield department, e.g. roblox")
    doc.add_argument("--title", help="override the title used for the default filename")
    doc.add_argument("--slug", help="override the file slug")
    doc.add_argument("--out", help="write here instead of initiatives/<slug>.md")
    doc.add_argument("--force", action="store_true", help="replace an existing initiative")
    doc.add_argument(
        "--keep-furniture",
        action="store_true",
        help="keep repeated running headers/footers from a PDF",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    source = Path(args.path).expanduser()
    try:
        document = extract(source, strip_furniture=not args.keep_furniture)
        title = (args.title or document.title).strip()
        text = build_initiative(args.department, document.body)
        slug = args.slug or slugify(title)
        target = Path(args.out).expanduser() if args.out else INITIATIVE_DIR / f"{slug}.md"
        write_initiative(target, text, force=args.force)
    except IntakeError as exc:
        print(f"intake: {exc}", file=sys.stderr)
        return EXIT_CONFIG

    print(f"title:      {title}")
    print(f"source:     {source} ({document.pages} page(s) of text)")
    print(f"initiative: {target} ({len(document.body)} chars)")
    print(f"next:       python3 scripts/overnight.py run {target} --dry-run")
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
