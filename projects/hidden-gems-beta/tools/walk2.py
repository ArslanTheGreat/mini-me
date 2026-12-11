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


OUT = ROOT + '/captures/look'


def pos():
    r = luau("local p = game:GetService('Players'):GetPlayers()[1] "
             "local c = p and p.Character local h = c and c:FindFirstChild('HumanoidRootPart') "
             "if not h then return '0 0 0' end "
             "return string.format('%.1f %.1f %.1f', h.Position.X, h.Position.Y, h.Position.Z)", dm='Server')
    return [float(v) for v in r.split()]


def aim(tx, ty, tz):
    code = ("local plr = game.Players.LocalPlayer local ch = plr.Character "
            "local h = ch and ch:FindFirstChild('HumanoidRootPart') if not h then return 'no char' end "
            "local cam = workspace.CurrentCamera local target = Vector3.new(%f,%f,%f) "
            "local dir = (target - h.Position) if dir.Magnitude < 0.1 then return 'close' end dir = dir.Unit "
            "cam.CameraType = Enum.CameraType.Scriptable "
            "cam.CFrame = CFrame.lookAt(h.Position - dir * 14 + Vector3.new(0, 6, 0), h.Position + dir * 12) return 'aimed'") % (tx, ty, tz)
    return luau(code, dm='Client', timeout=30)


def hold(seconds=1.5):
    call('user_keyboard_input', actions=[{"action": "keyDown", "key_code": "W"}], datamodel_type='Client', studio_id=SID)
    time.sleep(seconds)
    call('user_keyboard_input', actions=[{"action": "keyUp", "key_code": "W"}], datamodel_type='Client', studio_id=SID)
    time.sleep(0.25)


def step(label, target, tries, seconds=1.5, shotname=None):
    for i in range(tries):
        aim(*target)
        hold(seconds)
        p = pos()
        print(f'{label} {i} {p}', flush=True)
        if shotname and i == tries - 1:
            shot(OUT + f'/walk-{shotname}')
    return pos()


if __name__ == '__main__':
    # start at the foot of the stair on the street (setup only), then use keys for the route
    print(luau("local p = game:GetService('Players'):GetPlayers()[1] local c = p.Character "
               "c:PivotTo(CFrame.lookAt(Vector3.new(3760, 2, 890), Vector3.new(3760, 2, 862))) return 'placed'", dm='Server'))
    time.sleep(1.5)
    print('start', pos(), flush=True)
    shot(OUT + '/walk-start')
    step('up-stair', (3760, 10, 862), 6, 1.4, 'stair')
    step('terrace', (3760, 10, 878), 3, 1.2, 'terrace')
    step('bridge', (3760, 10, 948), 9, 1.4, 'bridge')
    step('down', (3760, 1, 978), 6, 1.4, 'down')
    print('end', pos(), flush=True)
