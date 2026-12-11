import sys, time, os
sys.path.insert(0, '/tmp')
from p44 import *

OUT = ROOT + '/captures/p58'
os.makedirs(OUT, exist_ok=True)

# The game camera script forces third person, so the photo camera is re-applied every frame.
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

SPOTS = {
    'gardens-a': ((3987, 120, 250), (3987, -100, -350)),
    'gardens-b': ((4100, 40, -100), (3950, -140, -450)),
    'abyss-a': ((4002, 120, 700), (4002, -300, -450)),
    'abyss-b': ((4002, -60, -50), (4002, -320, -500)),
    'cliffs-a': ((3995, 60, 900), (3995, -130, -280)),
    'cliffs-b': ((3000, 40, 300), (3995, -120, -280)),
    'falls-a': ((4225, 20, 300), (4225, -180, -348)),
    'falls-b': ((4225, 60, -100), (4225, -180, -400)),
    'gardens-c': ((3987, 40, -100), (3950, -120, -420)),
    'gardens-d': ((3500, -60, -300), (4000, -140, -450)),
    'falls-c': ((4350, -20, -100), (4200, -200, -400)),
    'falls-d': ((4225, -120, -150), (4225, -220, -420)),
    'pit-gardens': ((4002, 40, -40), (3960, -200, -400)),
    'pit-falls': ((4330, 0, -60), (4210, -220, -400)),
    'pit-abyss': ((4002, 90, 260), (4002, -320, -520)),
    'pit-cliffs': ((3995, 30, 120), (3995, -160, -320)),
    'town-wide': ((3750, 260, 1250), (4100, 0, 820)),
}


def shoot(tag, names):
    for name in names:
        pos, look = SPOTS[name]
        luau(HOLD % (pos[0], pos[1], pos[2], look[0], look[1], look[2]), dm='Client', timeout=30)
        time.sleep(1.3)
        shot('%s/%s-%s' % (OUT, tag, name))
        print(tag, name, flush=True)


if __name__ == '__main__':
    tag = sys.argv[1] if len(sys.argv) > 1 else 'before'
    names = sys.argv[2:] or list(SPOTS)
    shoot(tag, names)
