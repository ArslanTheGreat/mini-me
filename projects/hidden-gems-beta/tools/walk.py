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
os.makedirs(OUT, exist_ok=True)


def pos():
    r = luau("local p = game:GetService('Players'):GetPlayers()[1] "
             "local c = p and p.Character local h = c and c:FindFirstChild('HumanoidRootPart') "
             "if not h then return '0 0 0' end "
             "return string.format('%.1f %.1f %.1f', h.Position.X, h.Position.Y, h.Position.Z)", dm='Server')
    return [float(v) for v in r.split()]


def aim(tx, ty, tz):
    """Point the player's own third-person camera at the target, like a thumb does."""
    code = (
        "local plr = game.Players.LocalPlayer "
        "local ch = plr.Character "
        "local h = ch and ch:FindFirstChild('HumanoidRootPart') "
        "if not h then return 'no char' end "
        "local cam = workspace.CurrentCamera "
        "local target = Vector3.new(%f, %f, %f) "
        "local dir = (target - h.Position) "
        "if dir.Magnitude < 0.1 then return 'close' end "
        "dir = dir.Unit "
        "cam.CameraType = Enum.CameraType.Scriptable "
        "cam.CFrame = CFrame.lookAt(h.Position - dir * 14 + Vector3.new(0, 6, 0), h.Position + dir * 12) "
        "return 'aimed'"
    ) % (tx, ty, tz)
    return luau(code, dm='Client', timeout=30)


def hold(seconds=1.6, key='W'):
    call('user_keyboard_input', actions=[{"action": "keyDown", "key_code": key}], datamodel_type='Client', studio_id=SID)
    time.sleep(seconds)
    call('user_keyboard_input', actions=[{"action": "keyUp", "key_code": key}], datamodel_type='Client', studio_id=SID)
    time.sleep(0.25)


def walk_to(label, tx, ty, tz, tries=8, tag=''):
    for step in range(tries):
        p = pos()
        d = ((p[0] - tx) ** 2 + (p[2] - tz) ** 2) ** 0.5
        print(f'{label} step {step} at {p} dist {d:.1f}', flush=True)
        if d < 4:
            break
        aim(tx, ty, tz)
        hold(1.3)
    p = pos()
    print(f'{label} end {p}', flush=True)
    if tag:
        shot(OUT + f'/walk-{tag}')
    return p


if __name__ == '__main__':
    print('start', pos(), flush=True)
    shot(OUT + '/walk-0-spawn')
    walk_to('stair', 3760, 1, 886, 12, 'stair')
    walk_to('terrace', 3760, 10, 866, 8, 'terrace')
    walk_to('bridge', 3760, 10, 938, 14, 'bridge')
    walk_to('down', 3760, 1, 966, 10, 'down')
    print('end', pos(), flush=True)
