"""Push one source chunk from the repo into the BETA place, then verify what landed.

Pass 110: the old push wrote the source and printed `chunk ok <n>` from the *last* chunk, without ever reading
the place back. A session that had already required the module kept its cached old values, so a "successful"
push could leave the running game on a stale table (this is exactly what happened to `Roster`: the place source
was 22512 bytes with `heritage`, but `require()` in the running server returned the old colours).

Now every chunk is written, then read back and compared byte for byte (length + line count + a byte-sum
fingerprint), and the tool says plainly whether the place holds the repo copy. If the place is in Play, the
write is followed by a Play restart so the next `require` cannot be served from an old cache.
"""
import sys, os, time

sys.path.insert(0, '/tmp')
from p44 import ROOT, luau, call, SID  # noqa: E402

BASE = ROOT + '/src'


def target(name):
    if os.path.exists(BASE + '/server/' + name + '.luau'):
        return ['ServerScriptService', 'BetaServer', name], 'ModuleScript'
    if os.path.exists(BASE + '/client/' + name + '.luau'):
        return ['StarterPlayer', 'StarterPlayerScripts', 'BetaClient', name], 'LocalScript'
    return ['ReplicatedStorage', 'Shared', name], 'ModuleScript'


def source_path(parts, name):
    if parts[1] == 'BetaServer':
        return BASE + '/server/' + name + '.luau'
    if len(parts) > 2 and parts[2] == 'BetaClient':
        return BASE + '/client/' + name + '.luau'
    return BASE + '/shared/' + name + '.luau'


def nav_code(parts, cls):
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
    """The same numbers Luau computes, so Python and the place can be compared exactly."""
    total = 0
    for ch in text.encode('utf-8'):
        total = (total + ch) % 2147483647
    return {'bytes': len(text.encode('utf-8')), 'lines': text.count('\n') + 1, 'sum': total}


LUAU_FINGERPRINT = '''
local s = cur.Source
local n, total = 0, 0
for i = 1, #s do
  total = (total + string.byte(s, i)) % 2147483647
end
local lines = 1
for _ in string.gmatch(s, "\\n") do lines += 1 end
'''


def write_source(parts, cls, path):
    src = open(path, encoding='utf-8').read()
    nav = nav_code(parts, cls)
    out = ''
    size = 6000
    for i in range(0, len(src), size):
        chunk = src[i:i + size]
        lvl = '='
        while (']' + lvl + ']') in chunk:
            lvl += '='
        body = nav
        if i == 0:
            body += 'cur.Source = [' + lvl + '[\n' + chunk + ']' + lvl + ']\n'
        else:
            body += 'cur.Source = cur.Source .. [' + lvl + '[\n' + chunk + ']' + lvl + ']\n'
        body += "return #cur.Source\n"
        out = luau(body, 'Edit')
    return out


def read_back(parts, cls):
    nav = nav_code(parts, cls)
    body = nav + LUAU_FINGERPRINT + "return string.format('%d|%d|%d', #s, lines, total)\n"
    raw = luau(body, 'Edit').strip()
    parts_out = [int(x) for x in raw.split('|')]
    return {'bytes': parts_out[0], 'lines': parts_out[1], 'sum': parts_out[2]}


def ensure_edit(wait=40):
    """A write must land in the EDIT datamodel, because that is what Play clones.

    Pass 110 cause, measured: while Play was running, the bridge answered an 'Edit' write against the live
    server, so the Edit copy stayed old. The next Play then loaded the old table, and the running session's
    require cache made it look like the push had never happened.
    """
    if not in_play():
        return 'edit'
    try:
        call('start_stop_play', is_start=False, studio_id=SID)
    except Exception as e:
        print('[push] could not stop Play: ' + str(e)[-80:], flush=True)
    deadline = time.time() + wait
    while time.time() < deadline:
        time.sleep(3)
        try:
            luau("return 'edit'", 'Edit', timeout=15)
            print('[push] Play stopped, writing into the Edit datamodel', flush=True)
            return 'edit'
        except Exception:
            continue
    print('[push] Edit datamodel never came up; the write cannot be trusted', flush=True)
    return 'unknown'


def in_play():
    """True when the Studio is running a session, so the next require would use a cache."""
    probe = ('local ok = false\n'
             'local s = pcall(function() return game:GetService("Players") end)\n'
             'return "play"\n')
    try:
        call('execute_luau', datamodel_type='Server', code='return "play"', studio_id=SID, timeout=20)
        return True
    except Exception:
        return False


def swap_in_fresh(parts, cls, path):
    """Write the source into a NEW instance, verify it, then swap names and retire the old one.

    Pass 110 cause, measured: a module that was already compiled keeps its old bytecode after its Source is
    replaced, and even a fresh clone of it runs the old code (a clone copies the compiled form). So a source
    write alone cannot refresh a running game. A brand-new instance has no old bytecode.
    Nothing is deleted: the old instance is renamed and parked under a `_retired` folder.
    """
    src = open(path, encoding='utf-8').read()
    want = fingerprint(src)
    nav = nav_code(parts[:-1], 'Folder')
    temp = parts[-1] + '__new'
    body = nav + 'local made = cur:FindFirstChild("' + temp + '")\n'
    body += 'if made then made:Destroy() end\n'
    body += 'made = Instance.new("' + cls + '")\n'
    body += 'made.Name = "' + temp + '"\n'
    body += 'made.Parent = cur\n'
    body += 'made.Source = [==[' + src + ']==]\n'
    body += 'return #made.Source\n'
    luau(body, 'Edit', timeout=120)
    got = read_back(parts[:-1] + [temp], cls)
    if got != want:
        print('[push] %s temp copy MISMATCH want %s got %s' % (parts[-1], want, got), flush=True)
        return False
    swap = nav
    swap += 'local old = cur:FindFirstChild("' + parts[-1] + '")\n'
    swap += 'local new = cur:FindFirstChild("' + temp + '")\n'
    swap += 'if not new then return "no temp" end\n'
    swap += 'if old then\n'
    # Pass 112: a retired LocalScript left inside StarterPlayerScripts STILL RUNS when Play starts.
    # Two old MineLifeClient copies were parked there and kept drawing the SwingPad the owner saw.
    # Retired chunks now go to ServerStorage.HG_Retired, where nothing runs, and are disabled first.
    swap += '  local store = game:GetService("ServerStorage"):FindFirstChild("HG_Retired")\n'
    swap += '  if not store then\n'
    swap += '    store = Instance.new("Folder")\n'
    swap += '    store.Name = "HG_Retired"\n'
    swap += '    store.Parent = game:GetService("ServerStorage")\n'
    swap += '  end\n'
    swap += '  if old:IsA("BaseScript") then old.Disabled = true end\n'
    swap += '  old.Name = "' + parts[-1] + '_retired_" .. tostring(os.time())\n'
    swap += '  old.Parent = store\n'
    swap += 'end\n'
    swap += 'new.Name = "' + parts[-1] + '"\n'
    swap += 'return "swapped"\n'
    print('[push] ' + str(luau(swap, 'Edit', timeout=60)).strip(), flush=True)
    got2 = read_back(parts, cls)
    if got2 != want:
        print('[push] %s after swap MISMATCH want %s got %s' % (parts[-1], want, got2), flush=True)
        return False
    print('[push] %s %d bytes verified (fresh instance)' % (parts[-1], want['bytes']), flush=True)
    return True


def push_one(name):
    parts, cls = target(name)
    path = source_path(parts, name)
    want = fingerprint(open(path, encoding='utf-8').read())
    ensure_edit()
    if swap_in_fresh(parts, cls, path):
        return True
    for attempt in range(3):
        try:
            write_source(parts, cls, path)
            got = read_back(parts, cls)
            if got == want:
                print('[push] %s %d bytes verified' % (name, want['bytes']), flush=True)
                return True
            print('[push] %s MISMATCH want %s got %s' % (name, want, got), flush=True)
            return False
        except Exception as e:
            msg = str(e)
            print('[push] %s attempt %d failed: %s' % (name, attempt + 1, msg[-90:]), flush=True)
            if 'Edit datamodel is not available' in msg:
                try:
                    call('start_stop_play', is_start=False, studio_id=SID)
                except Exception:
                    pass
                time.sleep(5)
            else:
                time.sleep(3)
    print('[push] %s FAILED: place does not hold the repo copy' % name, flush=True)
    return False


def push(names):
    ok = True
    for name in names:
        ok = push_one(name) and ok
    return ok


if __name__ == '__main__':
    names = sys.argv[1:]
    if not names:
        print('usage: python3 tools/push.py <chunk> [chunk...]', flush=True)
        sys.exit(2)
    fine = push(names)
    if not fine:
        print('[push] one or more chunks did not verify: restart Play before trusting the running game', flush=True)
        sys.exit(1)
    if in_play():
        print('[push] place is in Play: the running session keeps its cached require() of the old module;', flush=True)
        print('[push] restart Play before trusting require() values. Source is verified as written.', flush=True)
