"""Four proof shots of the slow day/night cycle, from one village spot.

Pass 113. Master asked for a slow cycle and said it was always night. The cycle is held at a chosen hour with the
`HG_HoldHour` workspace attribute, which `DayCycle` reads every tick, so each shot is a real look at that hour and
not a guess. The camera is locked by a RenderStepped hook, because the game resets CameraType every frame.

Usage:  python3 tools/dayhours.py            # all four hours into captures/p113
        python3 tools/dayhours.py noon       # only the named hour
"""
import os
import sys
import time

sys.path.insert(0, '/tmp')
from p44 import ROOT, luau, shot  # noqa: E402

OUT = ROOT + '/captures/p113'
os.makedirs(OUT, exist_ok=True)

# name, hour, one line of what the hour should look like
HOURS = [
    ('morning', 8.0, 'bright warm morning, long soft shadows, haze lifting'),
    ('noon', 12.0, 'high warm sun, crisp stone, no wash-out'),
    ('dusk', 18.1, 'the old dusk look: amber sky shift, warm rim light'),
    ('night', 0.5, 'real night: dark sky, lanterns and area lights carry the village, paths still visible'),
]

# one village spot for all four: on the plaza edge, looking down the street towards the mine mouth
EYE = (3995, 9.5, 846)
AIM = (4010, 4.0, 780)
FOV = 70

CAM = '''
local Players = game:GetService("Players")
local cam = workspace.CurrentCamera
local run = game:GetService("RunService")
cam.CameraType = Enum.CameraType.Scriptable
cam.FieldOfView = {fov}
run.RenderStepped:Connect(function()
	local p = Players.LocalPlayer
	local char = p and p.Character
	if char and char:FindFirstChild("HumanoidRootPart") then
		char:PivotTo(CFrame.new({ex}, {ey}, {ez}))
	end
	cam.CameraType = Enum.CameraType.Scriptable
	cam.CFrame = CFrame.lookAt(Vector3.new({ex}, {ey}, {ez}), Vector3.new({ax}, {ay}, {az}))
end)
task.wait(0.6)
return "camera locked at {ex},{ey},{ez} looking at {ax},{ay},{az}"
'''.format(fov=FOV, ex=EYE[0], ey=EYE[1], ez=EYE[2], ax=AIM[0], ay=AIM[1], az=AIM[2])

READ = '''
local L = game:GetService("Lighting")
local atmo = L:FindFirstChildOfClass("Atmosphere")
return string.format("hour %s  clock %.2f  brightness %.2f  ambient %d,%d,%d  outdoor %d,%d,%d  shiftTop %d,%d,%d  exposure %.2f  haze %.2f",
	tostring(workspace:GetAttribute("HG_Hour")), L.ClockTime, L.Brightness,
	L.Ambient.R * 255, L.Ambient.G * 255, L.Ambient.B * 255,
	L.OutdoorAmbient.R * 255, L.OutdoorAmbient.G * 255, L.OutdoorAmbient.B * 255,
	L.ColorShift_Top.R * 255, L.ColorShift_Top.G * 255, L.ColorShift_Top.B * 255,
	L.ExposureCompensation, atmo and atmo.Haze or -1)
'''


def hold(hour):
    return luau('workspace:SetAttribute("HG_HoldHour", {0}) return "held {0}"'.format(hour),
                dm='Server', timeout=30)


def run(wanted=None):
    try:
        print('cycle live:', luau('return tostring(workspace:GetAttribute("HG_DayCycle"))', dm='Server', timeout=20))
    except Exception as e:
        print('no running server, so no shot: ' + str(e)[-120:])
        return 2
    try:
        print(luau(CAM, dm='Client', timeout=40))
    except Exception as e:
        print('camera hook failed: ' + str(e)[-120:])
        return 2
    for name, hour, expect in HOURS:
        if wanted and name not in wanted:
            continue
        print('--- ' + name + ' (' + str(hour) + '): ' + expect)
        print('  ' + hold(hour))
        time.sleep(1.0)  # the cycle writes on its 0.25 s step
        try:
            print('  ' + luau(READ, dm='Server', timeout=20))
        except Exception as e:
            print('  read failed: ' + str(e)[-80:])
        paths = shot('{0}/{1}'.format(OUT, name))
        print('  shot: ' + paths[-1])
    return 0


if __name__ == '__main__':
    names = sys.argv[1:] or None
    sys.exit(run(names))
