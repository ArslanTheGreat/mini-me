import sys, time, os
sys.path.insert(0, '/tmp')
from p44 import *

OUT = ROOT + '/captures/cast'
os.makedirs(OUT, exist_ok=True)

# One client call does everything: read the subject's live position, pick a clear camera spot,
# hold the camera every frame, so a moving creature cannot slip out of frame.
CLIENT = """
local name = '__NAME__'
local target = nil
for _, d in ipairs(workspace:GetDescendants()) do
  if d:IsA('Model') and d.Name == name then target = d break end
end
if not target then return 'missing' end
local pivot = target:GetPivot().Position
local params = RaycastParams.new()
local spot = nil
for i = 0, 7 do
  local a = i * math.pi / 4
  local dir = Vector3.new(math.cos(a), 0, math.sin(a))
  local probe = pivot + Vector3.new(0, 1.5, 0)
  if not workspace:Raycast(probe, dir * 9, params) then
    spot = probe + dir * 7 + Vector3.new(0, 1.2, 0)
    break
  end
end
if not spot then spot = pivot + Vector3.new(0, 4, 7) end
local cam = workspace.CurrentCamera
local RS = game:GetService('RunService')
_G.HG_CAM = { pos = spot, look = pivot + Vector3.new(0, 1.0, 0) }
if not _G.HG_CAM_CONN then
  _G.HG_CAM_CONN = RS.RenderStepped:Connect(function()
    local t = _G.HG_CAM
    if t then
      cam.CameraType = Enum.CameraType.Scriptable
      cam.CFrame = CFrame.lookAt(t.pos, t.look)
    end
  end)
end
return string.format('%s at %%.1f,%%.1f,%%.1f', name, pivot.X, pivot.Y, pivot.Z)
"""

if __name__ == '__main__':
    names = sys.argv[1:]
    for n in names:
        print(luau(CLIENT.replace('__NAME__', n), dm='Client', timeout=30), flush=True)
        time.sleep(0.5)
        shot(OUT + '/' + n)
