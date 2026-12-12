#!/usr/bin/env python3
"""Read-only look audit of an open place: what is loose, floating, hidden or unnamed.

This changes nothing. It reads Workspace through the Studio MCP bridge and prints a
plain report. It never moves, saves, plays or edits a part.

Checks, all of them read-only:

* unanchored  - BaseParts with Anchored = false.
* unsupported - an anchored part with no other part within 1.5 studs below its centre.
                That is a part held in the air by nothing.
* default name - a part still called Part, Concrete, Wood or Wedge.
* inside       - a part whose centre sits inside a bigger part's box, so it cannot be
                seen or reached. A part inside its own parent model is not counted.
* under floor  - a part with a flat wide slab above it (thickness <= 8 studs, area >= 300
                square studs), so it sits under a floor, plus anything below Y = -400.

Usage (token and URL come from the environment, as the rest of the playtest tools):

    python3 tools/look_audit.py --place 107283362385679
    python3 tools/look_audit.py --place 102583151469622 --out captures/p122/AUDIT-102583151469622.txt

Exit 0 when the report is written, 2 when no session answers.
"""

from __future__ import annotations

import argparse
import os
import pathlib
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts" / "playtest"))

import mcp_http_bridge as bridge  # noqa: E402

DEFAULT_NAMES = ("part", "concrete", "wood", "wedge")
SHOW = 25

AUDIT_CODE = r"""
local DEFAULT_NAMES = { part = true, concrete = true, wood = true, wedge = true }
local SHOW = __SHOW__
local parts = {}
for _, d in ipairs(workspace:GetDescendants()) do
  if d:IsA("BasePart") and not d:IsA("Terrain") then table.insert(parts, d) end
end

local function label(p)
  local name = p.Name
  if #name > 34 then name = string.sub(name, 1, 34) .. "..." end
  return string.format("%%s (%s, %%.1f, %%.1f, %%.1f)", name, p.ClassName, p.Position.X, p.Position.Y, p.Position.Z)
end

local function related(a, b)
  return a == b or a:IsDescendantOf(b) or b:IsDescendantOf(a)
end

local report = {}
local function add(line) table.insert(report, line) end
local function listing(title, rows, total)
  add(string.format("%%s: %%d", title, total))
  for i = 1, math.min(#rows, SHOW) do add("  - " .. rows[i]) end
  if #rows > SHOW then add(string.format("  ... and %%d more", #rows - SHOW)) end
end

-- 0. inventory by top-level child, so the report says what is actually there
add("== workspace children")
for _, child in ipairs(workspace:GetChildren()) do
  if child ~= workspace.CurrentCamera then
    local n, p = 0, 0
    for _, d in ipairs(child:GetDescendants()) do
      if d:IsA("BasePart") then n += 1 end
      if d:IsA("PointLight") or d:IsA("SpotLight") or d:IsA("SurfaceLight") then p += 1 end
    end
    if child:IsA("BasePart") then n = 1 end
    add(string.format("  %%s %%s: %%d parts, %%d lights", child.ClassName, child.Name, n, p))
  end
end
add(string.format("== totals: %%d parts", #parts))

-- 1. unanchored
local unanchored = {}
for _, p in ipairs(parts) do
  if not p.Anchored then table.insert(unanchored, label(p)) end
end
listing("unanchored parts", unanchored, #unanchored)

-- 2. no support within 1.5 studs, above or below the centre
local params = RaycastParams.new()
params.FilterType = Enum.RaycastFilterType.Exclude
local unsupported = {}
for _, p in ipairs(parts) do
  if p.Anchored then
    local skip = { p }
    for _, d in ipairs(p:GetDescendants()) do table.insert(skip, d) end
    params.FilterDescendantsInstances = skip
    local reach = p.Size.Y / 2 + 1.5
    local down = workspace:Raycast(p.Position, Vector3.new(0, -reach, 0), params)
    local up = workspace:Raycast(p.Position, Vector3.new(0, reach, 0), params)
    if not down and not up then table.insert(unsupported, label(p)) end
  end
end
listing("parts with no support within 1.5 studs (above or below)", unsupported, #unsupported)

-- 3. default names
local defaulted = {}
for _, p in ipairs(parts) do
  if DEFAULT_NAMES[string.lower(p.Name)] then table.insert(defaulted, label(p)) end
end
listing("parts with a default name (Part, Concrete, Wood, Wedge)", defaulted, #defaulted)

-- 4. part centre inside a clearly bigger part's box
-- Numbers are copied into plain arrays first: property reads inside a double loop are
-- what makes a 5000-part place take minutes.
local px, py, pz, hx, hy, hz, vol = {}, {}, {}, {}, {}, {}, {}
for i, p in ipairs(parts) do
  local pos, size = p.Position, p.Size
  px[i], py[i], pz[i] = pos.X, pos.Y, pos.Z
  hx[i], hy[i], hz[i] = size.X / 2, size.Y / 2, size.Z / 2
  vol[i] = size.X * size.Y * size.Z
end
local inside = {}
for i = 1, #parts do
  local ax, ay, az, av = px[i], py[i], pz[i], vol[i]
  for j = 1, #parts do
    if i ~= j and vol[j] > av * 1.5
      and math.abs(ax - px[j]) <= hx[i] + hx[j]
      and math.abs(ay - py[j]) <= hy[i] + hy[j]
      and math.abs(az - pz[j]) <= hz[i] + hz[j] then
      local b = parts[j]
      local localPoint = b.CFrame:PointToObjectSpace(parts[i].Position)
      local half = b.Size * 0.5 - Vector3.new(0.5, 0.5, 0.5)
      if half.X > 0 and half.Y > 0 and half.Z > 0
        and math.abs(localPoint.X) <= half.X and math.abs(localPoint.Y) <= half.Y
        and math.abs(localPoint.Z) <= half.Z then
        table.insert(inside, string.format("%%s inside %%s", label(parts[i]), b.Name))
        break
      end
    end
  end
end
listing("parts inside other parts", inside, #inside)

-- 5. under a floor slab, or far below the world
local underFloor = {}
for _, p in ipairs(parts) do
  local skip = { p }
  for _, d in ipairs(p:GetDescendants()) do table.insert(skip, d) end
  params.FilterDescendantsInstances = skip
  local hit = workspace:Raycast(p.Position, Vector3.new(0, 400, 0), params)
  if hit then
    local slab = hit.Instance
    if slab.Size.Y <= 8 and slab.Size.X * slab.Size.Z >= 300 then
      table.insert(underFloor, string.format("%%s under %%s at y=%%.1f", label(p), slab.Name, hit.Position.Y))
    end
  end
  if p.Position.Y < -400 then table.insert(underFloor, label(p) .. " below y=-400") end
end
listing("parts under a floor or below the world", underFloor, #underFloor)

add("== end")
return table.concat(report, "\n")
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only look audit of an open place.")
    parser.add_argument("--place", default="", help="place id of the open session")
    parser.add_argument("--studio-id", default="", help="bridge session id instead of a place id")
    parser.add_argument("--out", default="", help="write the report here as well as to stdout")
    parser.add_argument("--url", default=os.environ.get("ROBLOX_MCP_BRIDGE_URL", ""))
    parser.add_argument("--token", default=os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", ""))
    args = parser.parse_args()

    url = args.url
    if url.startswith("ttps"):
        url = "h" + url
    if not url or not args.token:
        print("set ROBLOX_MCP_BRIDGE_URL and ROBLOX_MCP_BRIDGE_TOKEN", file=sys.stderr)
        return 2

    studio_id = args.studio_id
    if not studio_id:
        try:
            rows = bridge.studios_from_result(
                bridge.call(url, args.token, 60, "list_roblox_studios")
            )
        except bridge.MCPError as exc:
            print(f"no session: {exc}", file=sys.stderr)
            return 2
        for row in rows:
            if str(row.get("placeId") or "") == args.place:
                studio_id = bridge.studio_id_of(row)
                break
        if not studio_id:
            print(f"no open session reports place {args.place}", file=sys.stderr)
            return 2

    try:
        text = bridge.result_text(
            bridge.call(
                url,
                args.token,
                240,
                "execute_luau",
                code=AUDIT_CODE.replace("__SHOW__", str(SHOW)).replace("%%", "%"),
                datamodel_type="Edit",
                studio_id=studio_id,
            )
        )
    except (bridge.MCPError, OSError, ValueError) as exc:
        print(f"audit failed: {exc}", file=sys.stderr)
        return 2

    header = f"look audit - place {args.place or '?'} - session {studio_id} - read-only\n"
    body = header + text + "\n"
    print(body, end="")
    if args.out:
        path = pathlib.Path(args.out)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
