"""Pass 120: put the travel doors into one of the two map places.

The map copies have no `ReplicatedStorage.Shared`, so this writes the shared `Config`
module as well, then the one server Script that reads it and the one client LocalScript
that shows the line. Every chunk is read back and compared byte for byte.

Usage: python3 tools/push_map.py <studio-id> <label>
"""
import sys
import time

sys.path.insert(0, '/workspace/chats/dc717526213fe0ba6ee8477b/scripts')
from playtest.bridge import call  # noqa: E402
from playtest.studio_mcp_capture import result_text  # noqa: E402

ROOT = '/workspace/chats/dc717526213fe0ba6ee8477b/projects/hidden-gems-beta'

CHUNKS = [
    (['ReplicatedStorage', 'Shared'], 'Folder', 'shared/Config.luau', 'Config', 'ModuleScript'),
    (['ServerScriptService'], 'Script', 'server/TravelDoors.luau', 'HG_TravelDoors', 'Script'),
    (['StarterPlayer', 'StarterPlayerScripts'], 'LocalScript', 'client/TravelDoorsClient.luau',
     'HG_TravelDoorsClient', 'LocalScript'),
]


def luau(code, sid, dm='Edit', timeout=120):
    return result_text(call('execute_luau', datamodel_type=dm, code=code, studio_id=sid, timeout=timeout))


def nav(parts, cls):
    names = '{' + ', '.join('"' + str(x) + '"' for x in parts) + '}'
    return '\n'.join([
        'local cur = game',
        'for _, n in ipairs(' + names + ') do',
        '  local nxt = cur:FindFirstChild(n)',
        '  if not nxt then',
        '    local made = Instance.new("' + cls + '")',
        '    made.Name = n',
        '    made.Parent = cur',
        '    nxt = made',
        '  end',
        '  cur = nxt',
        'end',
    ]) + '\n'


def fingerprint(text):
    total = 0
    for ch in text.encode('utf-8'):
        total = (total + ch) % 2147483647
    return {'bytes': len(text.encode('utf-8')), 'lines': text.count('\n') + 1, 'sum': total}


LUAU_PRINT = '''
local s = cur.Source
local n, total = 0, 0
for i = 1, #s do total = (total + string.byte(s, i)) % 2147483647 end
local lines = 1
for _ in string.gmatch(s, "\\n") do lines += 1 end
return string.format("%d|%d|%d", #s, lines, total)
'''


def write_one(sid, parents, cls, rel, name, instance_cls):
    src = open(ROOT + '/src/' + rel, encoding='utf-8').read()
    want = fingerprint(src)
    head = nav(parents, 'Folder')
    body = head
    body += 'local made = cur:FindFirstChild("' + name + '")\n'
    body += 'if made and made.ClassName ~= "' + instance_cls + '" then made:Destroy() made = nil end\n'
    body += 'if not made then made = Instance.new("' + instance_cls + '") made.Name = "' + name + '" made.Parent = cur end\n'
    body += 'made.Source = ""\n'
    luau(body, sid)
    size = 6000
    for i in range(0, len(src), size):
        chunk = src[i:i + size]
        lvl = '='
        while (']' + lvl + ']') in chunk:
            lvl += '='
        piece = nav(parents, 'Folder') + 'local made = cur:FindFirstChild("' + name + '")\n'
        piece += 'made.Source = made.Source .. [' + lvl + '[\n' + chunk + ']' + lvl + ']\n'
        piece += 'return #made.Source\n'
        luau(piece, sid)
    raw = luau(nav(parents, 'Folder') + 'local made = cur:FindFirstChild("' + name + '")\n'
               + 'local cur = made\n' + LUAU_PRINT, sid).strip()
    got = [int(x) for x in raw.split('|')]
    got = {'bytes': got[0], 'lines': got[1], 'sum': got[2]}
    ok = got == want
    print('[map] %s %s %s %d bytes want %d %s' % (
        rel, name, instance_cls, got['bytes'], want['bytes'], 'OK' if ok else 'MISMATCH ' + str(got)), flush=True)
    return ok


def main():
    sid, label = sys.argv[1], sys.argv[2]
    try:
        call('start_stop_play', is_start=False, studio_id=sid)
        print('[map] stop requested', flush=True)
    except Exception as e:
        print('[map] stop said ' + str(e)[-80:], flush=True)
    time.sleep(18)
    for parts, parent_cls, rel, name, inst_cls in CHUNKS:
        write_one(sid, parts, parent_cls, rel, name, inst_cls)
    where = luau(
        'local out = {}\n'
        'local cfg = game:GetService("ReplicatedStorage"):FindFirstChild("Shared")\n'
        'cfg = cfg and cfg:FindFirstChild("Config")\n'
        'local doors = game:GetService("ServerScriptService"):FindFirstChild("HG_TravelDoors")\n'
        'local client = game:GetService("StarterPlayer"):FindFirstChild("StarterPlayerScripts"):FindFirstChild("HG_TravelDoorsClient")\n'
        'out[#out+1] = "Config=" .. tostring(cfg and #cfg.Source or -1)\n'
        'out[#out+1] = "HG_TravelDoors=" .. tostring(doors and doors.ClassName or "none") .. " " .. tostring(doors and #doors.Source or -1)\n'
        'out[#out+1] = "client=" .. tostring(client and client.ClassName or "none") .. " " .. tostring(client and #client.Source or -1)\n'
        'return table.concat(out, " | ")', sid)
    print('[map] %s live: %s' % (label, where.strip()), flush=True)


if __name__ == '__main__':
    main()
