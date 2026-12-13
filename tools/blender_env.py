#!/usr/bin/env python3
"""Make Blender 4.5 run headless on a bare Debian 12 cloud box: no apt, no root changes.

Why: the Blender build links four graphics libraries the image does not ship. This fetches the
Debian 12 (bookworm) packages that hold them, unpacks only the .so files into .tools/libs2, and
writes the symlinks the loader expects. Then:
    LD_LIBRARY_PATH=$PWD/.tools/libs2 .tools/blender-4.5.0-linux-x64/blender -b -P blender/r15_rig.py
"""
import io
import lzma
import os
import re
import sys
import tarfile
import urllib.request

PACKAGES = ["libxfixes3", "libxi6", "libxkbcommon0", "libx11-6", "libxext6", "libxrender1",
            "libxau6", "libxdmcp6", "libglvnd0", "libgl1", "libglx0", "libegl1", "libgles2",
            "libbsd0", "libmd0",
            # this image also lacks these three, which the first fifteen do not bring in
            "libxcb1", "libsm6", "libice6"]
INDEX = "http://deb.debian.org/debian/dists/bookworm/main/binary-amd64/Packages.xz"
MIRROR = "http://deb.debian.org/debian/"
DEST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".tools", "libs2")


def ar_members(raw):
    assert raw[:8] == b"!<arch>\n", "not an ar archive"
    i, out = 8, []
    while i < len(raw):
        header = raw[i:i + 60]
        i += 60
        name = header[:16].decode().strip().rstrip("/")
        size = int(header[48:58].decode().strip())
        out.append((name, raw[i:i + size]))
        i += size + (size % 2)
    return out


def main() -> int:
    os.makedirs(DEST, exist_ok=True)
    index = lzma.decompress(urllib.request.urlopen(INDEX, timeout=120).read()).decode("utf-8", "replace")
    wanted = {}
    for block in index.split("\n\n"):
        m = re.search(r"^Package: (.+)$", block, re.M)
        f = re.search(r"^Filename: (.+)$", block, re.M)
        if m and f and m.group(1) in PACKAGES:
            wanted[m.group(1)] = f.group(1)
    missing = [p for p in PACKAGES if p not in wanted]
    if missing:
        print("not in the bookworm index:", " ".join(missing))
    for name, path in sorted(wanted.items()):
        raw = urllib.request.urlopen(MIRROR + path, timeout=120).read()
        for member, data in ar_members(raw):
            if not member.startswith("data.tar"):
                continue
            stream = io.BytesIO(lzma.decompress(data)) if member.endswith(".xz") else io.BytesIO(data)
            with tarfile.open(fileobj=stream) as tf:
                for item in tf.getmembers():
                    if ".so" in item.name and item.isfile():
                        with open(os.path.join(DEST, os.path.basename(item.name)), "wb") as fh:
                            fh.write(tf.extractfile(item).read())
        print("ok", name, path.split("/")[-1])
    for fn in os.listdir(DEST):
        m = re.match(r"(.+\.so\.\d+)\..*", fn)
        if m:
            link = os.path.join(DEST, m.group(1))
            if not os.path.exists(link):
                os.symlink(fn, link)
    print("done:", DEST)
    print("run:", "LD_LIBRARY_PATH=$PWD/.tools/libs2 .tools/blender-4.5.0-linux-x64/blender -b -P blender/r15_rig.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
