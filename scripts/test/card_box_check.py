#!/usr/bin/env python3
"""Card Audit Pass 82: check every drawn fallback card shape stays inside the card box.

Runs the real CardArt.draw under Luau for all 43 girls at both real slot sizes:
  132 x 200 at UIScale 1.0 (phone) and 264 x 400 at UIScale 2.0 (tablet).
Fails non-zero if any visible shape sits outside 0..W, 0..H at either size, or if
the crest, first-letter badge or name is missing from the card box.

Run:
  python3 scripts/test/card_box_check.py
  python3 scripts/test/card_box_check.py --json
TEST ONLY. Reads files only.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from card_pass45_pin import ROOT, ROSTER, ART  # noqa: E402

SHIM = HERE / "card_fallback_shim.luau"

LUAU_TEST = r'''
local Roster = (function()
__ROSTER__
end)()
local CardArt = (function()
__ART__
end)()
local function esc(s) return string.gsub(tostring(s), "\t", " ") end
local function bounds(inst, ox, oy, pw, ph)
  local p = rawget(inst, "_props")
  local pos = p.Position or UDim2.fromOffset(0, 0)
  local size = p.Size or UDim2.fromOffset(0, 0)
  local ap = p.AnchorPoint or Vector2.new(0, 0)
  local x = ox + pos.xs * pw + pos.xo
  local y = oy + pos.ys * ph + pos.yo
  local w = size.xs * pw + size.xo
  local h = size.ys * ph + size.yo
  local x0 = x - (ap.X or 0) * w
  local y0 = y - (ap.Y or 0) * h
  local r = tonumber(p.Rotation) or 0
  local minx, miny, maxx, maxy = x0, y0, x0 + w, y0 + h
  if r ~= 0 then
    local cx, cy = x0 + w / 2, y0 + h / 2
    local rad = math.rad(r)
    local c, s = math.cos(rad), math.sin(rad)
    local xs, ys = {}, {}
    for _, pair in ipairs({ { -w / 2, -h / 2 }, { w / 2, -h / 2 }, { w / 2, h / 2 }, { -w / 2, h / 2 } }) do
      table.insert(xs, cx + pair[1] * c - pair[2] * s)
      table.insert(ys, cy + pair[1] * s + pair[2] * c)
    end
    minx, miny, maxx, maxy = math.min(table.unpack(xs)), math.min(table.unpack(ys)), math.max(table.unpack(xs)), math.max(table.unpack(ys))
  end
  return x0, y0, w, h, minx, miny, maxx, maxy
end
local function walk(inst, path, ox, oy, pw, ph, scale, cw, ch, out)
  local p = rawget(inst, "_props")
  local name = path .. "/" .. tostring(p.Name)
  local x0, y0, w, h, minx, miny, maxx, maxy = bounds(inst, ox, oy, pw, ph)
  local cls = tostring(p.ClassName)
  local visible = p.Visible ~= false
  if visible and (cls == "Frame" or cls == "TextLabel" or cls == "ImageLabel") and w > 0 and h > 0 and path ~= "" then
    -- screen box for this card size (root card is centred in the slot, scaled by UIScale)
    local sx0 = (cw - 132 * scale) / 2 + minx * scale
    local sy0 = (ch - 200 * scale) / 2 + miny * scale
    local sx1 = (cw - 132 * scale) / 2 + maxx * scale
    local sy1 = (ch - 200 * scale) / 2 + maxy * scale
    local outside = sx0 < -0.01 or sy0 < -0.01 or sx1 > cw + 0.01 or sy1 > ch + 0.01
    print("BOX\t" .. table.concat({ tostring(outside), tostring(p.Name), cls, string.format("%.2f,%.2f,%.2f,%.2f", sx0, sy0, sx1, sy1), string.format("%.2f,%.2f,%.2f,%.2f", minx, miny, maxx, maxy), name }, "\t"))
  end
  for _, c in ipairs(rawget(inst, "_children")) do
    local cp = rawget(c, "_props")
    local ccls = tostring(cp.ClassName)
    if ccls ~= "UIScale" and ccls ~= "UICorner" and ccls ~= "UIGradient" and ccls ~= "UIStroke" then
      walk(c, name, x0, y0, w, h, scale, cw, ch, out)
    else
      -- UIStroke and similar do not lay out children; skip their default zero box
    end
  end
end
local holder = Instance.new("Frame")
local sizes = { { 132, 200, 1.0 }, { 264, 400, 2.0 } }
for _, g in ipairs(Roster.all) do
  for _, sz in ipairs(sizes) do
    holder.AbsoluteSize = Vector2.new(sz[1], sz[2])
    holder:ClearAllChildren()
    local root = CardArt.draw(holder, g, { met = true, bond = 0.5, count = 3 })
    local scale = sz[3]
    for _, c in ipairs(root:GetChildren()) do
      if c.ClassName == "UIScale" then scale = c.Scale end
    end
    print("CARD\t" .. table.concat({ g.id, tostring(sz[1]), tostring(sz[2]), tostring(scale), tostring(root ~= nil) }, "\t"))
    -- root is the card frame; inspect its descendants in design coordinates 132 x 200
    walk(root, "", 0, 0, 132, 200, scale, sz[1], sz[2], {})
  end
end
'''


def luau_binary() -> str:
    candidates = [
        os.environ.get("LUAU_BIN") or "",
        str(ROOT / ".tools" / "luau"),
        str(ROOT / ".tools" / "dl" / "luau" / "luau"),
        shutil.which("luau") or "",
        "/tmp/luau-pass77/luau",
    ]
    for path in candidates:
        if path and Path(path).is_file():
            return path
    raise RuntimeError("no luau binary found (set LUAU_BIN or install /tmp/luau-pass77/luau)")


def run_probe() -> dict:
    roster = ROSTER.read_text(encoding="utf-8")
    art = ART.read_text(encoding="utf-8")
    harness = SHIM.read_text(encoding="utf-8") + LUAU_TEST.replace("__ROSTER__", roster).replace("__ART__", art)
    with tempfile.TemporaryDirectory(prefix="card-box-check-") as td:
        path = Path(td) / "harness.luau"
        path.write_text(harness, encoding="utf-8")
        proc = subprocess.run([luau_binary(), str(path)], text=True, capture_output=True, timeout=120)
    if proc.returncode != 0:
        raise RuntimeError("luau box probe failed: " + (proc.stderr or proc.stdout)[-2000:])
    cards: dict[str, dict] = {}
    cur = None
    for line in proc.stdout.splitlines():
        parts = line.split("\t")
        if parts[0] == "CARD":
            cur = {"id": parts[1], "size": f"{parts[2]}x{parts[3]}", "scale": float(parts[4]),
                   "drawn": parts[5] == "true", "boxes": []}
            cards[parts[1] + "@" + cur["size"]] = cur
        elif parts[0] == "BOX" and cur is not None:
            cur["boxes"].append({
                "outside": parts[1] == "true", "name": parts[2], "class": parts[3],
                "screen": parts[4], "local": parts[5], "path": parts[6] if len(parts) > 6 else "",
            })
    girls = []
    for gid in sorted({k.split("@")[0] for k in cards}):
        entry = {"id": gid, "sizes": {}}
        for key in ("132x200", "264x400"):
            c = cards.get(gid + "@" + key)
            if not c:
                raise RuntimeError(f"missing probe result for {gid} at {key}")
            boxes = c["boxes"]
            outside = [b for b in boxes if b["outside"]]
            crest = [b for b in boxes if b["name"] == "Crest" and b.get("path", "").endswith("/Hero/Crest")]
            letter = [b for b in boxes if b["name"] == "Hero letter"]
            name = [b for b in boxes if b["name"] == "Hero name"]
            entry["sizes"][key] = {
                "scale": c["scale"], "drawn": c["drawn"], "shapes": len(boxes), "outside": outside,
                "crest_inside": bool(crest) and all(not b["outside"] for b in crest),
                "letter_inside": bool(letter) and all(not b["outside"] for b in letter),
                "name_inside": bool(name) and all(not b["outside"] for b in name),
                "crest_box": crest[0]["screen"] if crest else None,
                "letter_box": letter[0]["screen"] if letter else None,
                "name_box": name[0]["screen"] if name else None,
            }
        girls.append(entry)
    return {"girls": girls}


def check() -> dict:
    data = run_probe()
    girls = data["girls"]
    bad = []
    marks_ok = True
    for g in girls:
        for key, row in g["sizes"].items():
            if row["outside"]:
                bad.append({"id": g["id"], "size": key, "outside": row["outside"]})
            if not row["drawn"] or not (row["crest_inside"] and row["letter_inside"] and row["name_inside"]):
                marks_ok = False
                bad.append({"id": g["id"], "size": key, "marks": {
                    "drawn": row["drawn"], "crest": row["crest_inside"],
                    "letter": row["letter_inside"], "name": row["name_inside"]}})
    out = {
        "girls": len(girls),
        "sizes": ["132x200@1.0", "264x400@2.0"],
        "checked": sum(len(g["sizes"]) for g in girls),
        "outside": sum(len(g["sizes"][k]["outside"]) for g in girls for k in g["sizes"]),
        "marks_ok": marks_ok,
        "bad": bad,
        "results": girls,
    }
    out["ok"] = out["outside"] == 0 and out["marks_ok"] and out["girls"] == 43 and out["checked"] == 86
    return out


def line(result: dict) -> str:
    if result["ok"]:
        return (f"CARD BOX CHECK: OK {result['girls']}/43 girls at 132x200 scale 1.0 and 264x400 scale 2.0 - "
                "crest, first-letter badge and name inside; 0 shapes outside the card box")
    return (f"CARD BOX CHECK: FAIL outside={result['outside']} marks_ok={result['marks_ok']} "
            f"checked={result['checked']} bad={result['bad'][:3]}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    result = check()
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(line(result))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
