import sys, time, os
sys.path.insert(0, '/tmp')
from p44 import *


def _refuse_if_players(call, url, token, studio_id):
    """Pass 110: never move a player who is really playing. Returns True when the run must stop."""
    try:
        raw = result_text(call(url, token, 30, "execute_luau", studio_id=studio_id, datamodel_type="Server",
                               code="local n={} for _,p in ipairs(game:GetService('Players'):GetPlayers()) do table.insert(n,p.Name) end return table.concat(n, ',')"))
    except Exception as exc:
        print(f"[Probe] REFUSED: could not read the player list ({str(exc)[-120:]}); nothing was moved")
        return True
    names = [n for n in str(raw).strip().split(",") if n]
    if names:
        print(f"[Probe] REFUSED: {len(names)} player(s) in the server ({', '.join(names)}); the rig only runs in a place with no player")
        return True
    return False


OUT = ROOT + '/captures/cast'
os.makedirs(OUT, exist_ok=True)

# The game's own camera script forces third person, so the photo camera is re-applied every frame.
HOLD = """
local cam = workspace.CurrentCamera
local RS = game:GetService('RunService')
_G.HG_CAM = { pos = Vector3.new(%f, %f, %f), look = Vector3.new(%f, %f, %f) }
if not _G.HG_CAM_CONN then
  _G.HG_CAM_CONN = RS.RenderStepped:Connect(function()
    local t = _G.HG_CAM
    if t then
      cam.CameraType = Enum.CameraType.Scriptable
      cam.CFrame = CFrame.lookAt(t.pos, t.look)
    end
  end)
end
return 'held'
"""


def fetch():
    code = """
local out = {}
for _, m in ipairs(workspace.TownFolk:GetChildren()) do
  local head = m:FindFirstChild('Head') or m:FindFirstChild('HumanoidRootPart')
  if head then
    local sz = m:GetExtentsSize()
    table.insert(out, string.format('%s|%.1f|%.1f|%.1f|%.1f', m.Name, head.Position.X, head.Position.Y, head.Position.Z, math.max(sz.X, sz.Z)))
  end
end
for _, d in ipairs(workspace:GetDescendants()) do
  if d:IsA('Model') and d:GetAttribute('MaxHP') then
    local p = d:GetPivot().Position
    local sz = d:GetExtentsSize()
    table.insert(out, string.format('CREATURE_%s|%.1f|%.1f|%.1f|%.1f', d.Name, p.X, p.Y, p.Z, math.max(sz.X, sz.Z)))
  end
end
return table.concat(out, ';')
"""
    raw = luau(code, dm='Server', timeout=60)
    rows = []
    for item in raw.split(';'):
        parts = item.split('|')
        if len(parts) == 5:
            rows.append((parts[0], float(parts[1]), float(parts[2]), float(parts[3]), float(parts[4])))
    return rows


def frame(name, x, y, z, size=4.0):
    dist = 5.0 + size * 0.8
    code = """
local head = Vector3.new(%f, %f, %f)
local params = RaycastParams.new()
local best = nil
for i = 0, 7 do
  local a = i * math.pi / 4
  local dir = Vector3.new(math.cos(a), 0, math.sin(a))
  local spot = head + dir * %f + Vector3.new(0, 2.2, 0)
  local box = workspace:GetPartBoundsInBox(CFrame.new(spot), Vector3.new(2.0, 2.0, 2.0))
  if #box == 0 and not workspace:Raycast(head, dir * (%f + 4), params) then best = spot break end
end
if not best then best = head + Vector3.new(0, 0.2, %f) end
return string.format('%%.1f|%%.1f|%%.1f', best.X, best.Y, best.Z)
""" % (x, y, z, dist, dist, dist)
    raw = luau(code, dm='Server', timeout=30)
    px, py, pz = [float(v) for v in raw.split('|')]
    luau(HOLD % (px, py, pz, x, y + size * 0.4, z), dm='Client', timeout=30)
    time.sleep(1.2)
    shot(OUT + '/' + name)


def lights(on):
    if on:
        luau("local L = game:GetService('Lighting') L.ClockTime = 17.4 L.Brightness = 1.9 return 'lit'", dm='Server', timeout=20)
    else:
        luau("local L = game:GetService('Lighting') L.ClockTime = 18.1 L.Brightness = 1.5 return 'dusk'", dm='Server', timeout=20)


if __name__ == '__main__':
    rows = fetch()
    print('subjects', len(rows), flush=True)
    seen = {}
    for name, x, y, z, size in rows:
        seen[name] = seen.get(name, 0) + 1
        label = name if seen[name] == 1 else '%s_%d' % (name, seen[name])
        frame(label, x, y, z, size)
        print('shot', label, flush=True)
