import sys, os, time
sys.path.insert(0, '/tmp')
from p44 import *

OUT = ROOT + '/captures/look'
os.makedirs(OUT, exist_ok=True)

# Fixed camera spots: (x, y, z) where the player stands, (x, y, z) where they look.
SPOTS = {
    'plaza':      ((3995, 8, 826),  (3995, 5, 770)),
    'street':     ((3800, 12, 900), (4210, 3, 872)),
    'shop':       ((4248, 8, 792),  (4248, 2, 726)),
    'minemouth':  ((4000, 11, 762), (4000, 1, 734)),
    'tier2':      ((4095, -74, 622), (4095, -82, 600)),
}

def frame(name, tag):
    pos, look = SPOTS[name]
    luau(("local p = game:GetService('Players'):GetPlayers()[1] "
          "if p and p.Character then p.Character:PivotTo(CFrame.lookAt(Vector3.new(%f,%f,%f), Vector3.new(%f,%f,%f))) end "
          "return 'moved'") % (pos + look), dm='Server')
    time.sleep(1.2)
    paths = shot('%s/%s-%s' % (OUT, tag, name))
    print(tag, name, paths[-1])

if __name__ == '__main__':
    tag = sys.argv[1] if len(sys.argv) > 1 else 'before'
    names = sys.argv[2:] or list(SPOTS)
    for n in names:
        frame(n, tag)
