"""Verify the generated v59 asset catalog, Luau table and individual sheets.

Run from lead-agent-system:
  python3 scripts/world_forge/check.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import build_catalog as forge

ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "projects" / "hidden-gems"
FORGE = PROJECT / "assets" / "forge"
SHEETS = PROJECT / "assets" / "specs" / "forge"
LUAU = PROJECT / "src" / "shared" / "AssetForgeData.luau"
LUAU_PARTS = [PROJECT / "src" / "shared" / f"AssetForgeData{part}.luau" for part in ("A", "B", "C")]

EXPECTED_FAMILIES = {
    "gem": 21,
    "card": 12,
    "muse": 12,
    "creature": 9,
    "boss": 1,
    "character": 14,
    "machine": 7,
    "tool": 11,
    "place": 21,
    "structure": 8,
}
EXPECTED_COVERAGE = {
    "gems": 21,
    "cards": 12,
    "muses": 12,
    "creatures": 10,
    "characters": 14,
    "machines": 7,
    "tools": 11,
    "places": 21,
    "structures": 8,
}
REQUIRED = (
    "id",
    "family",
    "source",
    "name",
    "runtime",
    "role",
    "hero",
    "turnaround",
    "exploded",
    "overview",
    "proportions",
    "palette",
    "glow",
    "motion",
    "conflict",
    "collision",
    "lod",
    "pivot",
)


def main() -> None:
    forge.main()
    catalog = json.loads((FORGE / "catalog.json").read_text(encoding="utf-8"))
    entries = catalog["entries"]
    assert catalog["asset_count"] == 116, catalog["asset_count"]
    assert catalog["families"] == EXPECTED_FAMILIES, catalog["families"]
    assert catalog["coverage"] == EXPECTED_COVERAGE, catalog["coverage"]
    seen = set()
    for entry in entries:
        assert entry["id"] not in seen, entry["id"]
        seen.add(entry["id"])
        for field in REQUIRED:
            value = entry.get(field)
            assert isinstance(value, str) and value.strip(), (entry["id"], field)
        assert isinstance(entry["parts"], int) and entry["parts"] > 0
        mesh = entry["mesh"]
        assert mesh["kind"] and mesh["width"] > 0 and mesh["height"] > 0 and mesh["depth"] > 0
        assert len(mesh["colors"]) >= 1
        assert isinstance(mesh["meshable"], bool)
        sheet = SHEETS / entry["family"] / f"{entry['id']}.md"
        assert sheet.is_file(), sheet
        text = sheet.read_text(encoding="utf-8")
        for heading in (
            "## Hero view",
            "## Turnaround view",
            "## Exploded structural view",
            "## Seven-point numerical build",
            "## Mesh block",
            "## Verification rule",
        ):
            assert heading in text, (entry["id"], heading)
    assert LUAU.is_file() and LUAU.stat().st_size < 200_000, LUAU
    for part in LUAU_PARTS:
        assert part.is_file(), part
        assert part.stat().st_size < 200_000, (part, part.stat().st_size)
    source = "\n".join(path.read_text(encoding="utf-8") for path in LUAU_PARTS)
    assert source.count("id = ") == 116, source.count("id = ")
    assert "return {" in source and "--!strict" in source
    manifest = json.loads((FORGE / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["asset_count"] == 116
    assert len(manifest["entries"]) == 116
    print("PASS 116 assets")
    print("families", json.dumps(catalog["families"], sort_keys=True))
    print("coverage", json.dumps(catalog["coverage"], sort_keys=True))
    print("sheets", len(list(SHEETS.rglob("*.md"))))


if __name__ == "__main__":
    main()
