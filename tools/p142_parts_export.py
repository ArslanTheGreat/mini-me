#!/usr/bin/env python3
"""Export the whole workspace as a `place_snapshot.py --parts` file, in chunks the bridge can return.

The desk is still fixing `place_snapshot take --parts`, so this writes the file itself: it asks Studio for
`Workspace` parts 800 at a time (about 76 KB a chunk, under the bridge's 100 KB return), then joins the rows.

    python3 tools/p142_parts_export.py captures/snapshots/parts-<stamp>.json
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import beta_push  # noqa: E402

CHUNK = 600

# The town only exists in a Play session, and Studio refuses the Edit datamodel while it runs, so the
# datamodel is selectable: PLACE_DM=Server reads the running town, the default reads the saved place.
DM = os.environ.get("PLACE_DM", "Edit")

# The bridge cuts a returned string at about 100 KB, so a row is five fields in one line, not JSON:
#   path|name|x,y,z|sx,sy,sz|visible   (1 = transparency under 1)
TEMPLATE = """local START = %d
local COUNT = %d
local rows = {}
local seen = {}
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("BasePart") then
		local p = d.Position
		local s = d.Size
		-- many parts share a full name (a Folder of "Part" children), so a repeat carries its count
		local path = d:GetFullName()
		seen[path] = (seen[path] or 0) + 1
		if seen[path] > 1 then
			path = path .. "#" .. tostring(seen[path])
		end
		table.insert(rows, string.format("%%s|%%s|%%.3f,%%.3f,%%.3f|%%.3f,%%.3f,%%.3f|%%d",
			path, d.Name, p.X, p.Y, p.Z, s.X, s.Y, s.Z, (d.Transparency < 1) and 1 or 0))
	end
end
local total = #rows
local slice = table.move(rows, START, math.min(START + COUNT - 1, total), 1, {})
return string.format("TOTAL %%d\\n%%s", total, table.concat(slice, "\\n"))
"""


def chunk(start: int) -> tuple[int, list[dict]]:
    answer = beta_push.text(TEMPLATE % (start, CHUNK), DM, 180.0)
    head, _, payload = answer.partition("\n")
    if not head.startswith("TOTAL "):
        raise RuntimeError("unexpected answer: " + answer[:300])
    total = int(head.split()[1])
    rows = []
    for line in payload.splitlines():
        if not line.strip():
            continue
        fields = line.split("|")
        path, name, pos, size = fields[:4]
        rows.append({
            "path": path,
            "name": name,
            "pos": [float(x) for x in pos.split(",")],
            "size": [float(x) for x in size.split(",")],
            "visible": len(fields) < 5 or fields[4].strip() != "0",
        })
    return total, rows


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "captures" / "snapshots" / "parts.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    total, first = chunk(1)
    rows = list(first)
    start = 1 + CHUNK
    while start <= total:
        _, part = chunk(start)
        if not part:
            break
        rows.extend(part)
        print(f"  {len(rows)}/{total}", flush=True)
        start += CHUNK
    seen = set()
    unique = []
    for row in rows:
        if row["path"] in seen:
            continue
        seen.add(row["path"])
        unique.append(row)
    out.write_text(json.dumps(unique, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {out}: {len(unique)} parts of {total} seen")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
