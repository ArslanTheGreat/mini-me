#!/usr/bin/env python3
"""Diff two place files and print what changed, in a short readable list.

    python3 scripts/place_diff.py old.rbxlx new.rbxlx
    python3 scripts/place_diff.py captures/snapshots/beta-v393.rbxl beta-v394.rbxl --limit 20

A place file is any of the three shapes this repo holds:

- a **binary** place (`.rbxl`): the format Roblox downloads from the Open Cloud place
  version endpoint. Chunks are compressed with Zstandard, and their numbers are stored
  in Roblox's own layout, so this tool reads that layout itself. It needs a zstd decoder
  (`zstd` on the PATH, or the `zstandard` Python module).
- an **XML** place (`.rbxlx`): the format Studio saves as text.
- a **parts export** (`.json`): a list of rows with `path`, `pos` and `size`, as
  `scripts/place_snapshot.py take` writes.

It prints what a save changed: **parts added**, **parts removed**, **parts moved** with the
distance in studs, **parts resized**, and every **script** or **attribute** change. Two files
that match print `nothing changed`.

WHAT IT WILL NOT DO
    It never skips a thing it cannot read. A chunk, a property type or an instance it cannot
    parse is counted and printed as an `UNREAD` line, and the tool exits 3, so a save gate or a
    reader can never mistake a half-read file for a clean one. A file it cannot open at all
    exits 1 and says which file and why.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import shutil
import struct
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree

MOVE = 0.01
RESIZE = 0.01

BIN_MAGIC = b"<roblox!"
TEXT_MAGIC = b"<roblox"
ZSTD_MAGIC = b"\x28\xb5\x2f\xfd"

STRING, VECTOR3, CFRAME, SHARED_STRING = 0x01, 0x0E, 0x10, 0x1C
# `size` is the serialized name BasePart.Size carries, and the GUI classes carry a `Size`
# that is a UDim2, which is a screen box and not a part.
WANTED = {"Name", "CFrame", "Size", "size", "Source", "AttributesSerialize"}


class Unreadable(Exception):
    """A file, or a part of one, that this tool cannot read. Always said, never skipped."""


class Thing:
    """One instance in a place, as far as a diff needs it."""

    __slots__ = ("path", "cls", "part", "pos", "size", "source", "attributes")

    def __init__(self, path: str, cls: str):
        self.path = path
        self.cls = cls
        self.part = False
        self.pos: tuple[float, float, float] | None = None
        self.size: tuple[float, float, float] | None = None
        self.source: str | None = None
        self.attributes: str | None = None


class Place:
    def __init__(self, path: Path, kind: str, things: dict[str, Thing], unread: list[str]):
        self.path = path
        self.kind = kind
        self.things = things
        self.unread = unread

    @property
    def parts(self) -> int:
        return sum(1 for thing in self.things.values() if thing.part)


# ------------------------------------------------------------------ reading

def read_place(path: Path) -> Place:
    try:
        data = path.read_bytes()
    except OSError as error:
        raise Unreadable("cannot open %s: %s" % (path, error)) from error
    if data[:8] == BIN_MAGIC:
        return read_binary(path, data)
    head = data.lstrip()[:16]
    if head.startswith(TEXT_MAGIC):
        return read_xml(path, data.decode("utf-8", "replace"))
    if head[:1] in (b"[", b"{"):
        return read_parts_json(path, data)
    raise Unreadable("%s is not a place file this tool knows: its first bytes are %r. "
                     "A binary place starts with %r, an XML place with %r, a parts export "
                     "with '[' or '{'." % (path, data[:16], BIN_MAGIC, TEXT_MAGIC))


def read_parts_json(path: Path, data: bytes) -> Place:
    try:
        payload = json.loads(data.decode("utf-8"))
    except (ValueError, UnicodeDecodeError) as error:
        raise Unreadable("cannot read %s as JSON: %s" % (path, error)) from error
    rows = payload.get("parts", []) if isinstance(payload, dict) else payload
    if not isinstance(rows, list):
        raise Unreadable("%s has no list of parts" % path)
    things: dict[str, Thing] = {}
    unread: list[str] = []
    for index, row in enumerate(rows):
        if not isinstance(row, dict) or not (row.get("path") or row.get("name")):
            unread.append("row %d in %s has no path or name" % (index, path.name))
            continue
        name = str(row.get("path") or row.get("name"))
        thing = Thing(unique(things, name), str(row.get("class") or "Part"))
        thing.part = True
        thing.pos = triple(row.get("pos"))
        thing.size = triple(row.get("size"))
        things[thing.path] = thing
    return Place(path, "parts export", things, unread)


def read_xml(path: Path, text: str) -> Place:
    try:
        root = ElementTree.fromstring(text)
    except ElementTree.ParseError as error:
        raise Unreadable("cannot read %s as XML: %s" % (path, error)) from error
    things: dict[str, Thing] = {}
    unread: list[str] = []

    def walk(item, parent: str):
        cls = item.get("class") or "?"
        held = {child.get("name"): child for child in item.find("Properties") or []}
        label = held.get("Name")
        if label is None:
            unread.append("a %s in %s has no Name property, so it cannot be named"
                          % (cls, path.name))
            name = cls
        else:
            name = text_of(label) or cls
        thing = Thing(unique(things, (parent + "." if parent else "") + name), cls)
        frame = held.get("CFrame") or held.get("CoordinateFrame")
        if frame is not None:
            thing.pos = frame_xyz(frame)
        size = held.get("Size") or held.get("size")
        if size is not None:
            thing.size = frame_xyz(size)
        thing.part = thing.pos is not None and thing.size is not None
        source = held.get("Source")
        if source is not None:
            thing.source = source.text or ""
        attributes = held.get("AttributesSerialize")
        if attributes is not None:
            thing.attributes = attributes.text or ""
        things[thing.path] = thing
        for child in item:
            if child.tag == "Item":
                walk(child, thing.path)

    for child in root:
        if child.tag == "Item":
            walk(child, "")
    return Place(path, "XML place", things, unread)


def text_of(element) -> str:
    return (element.text or "").strip()


def frame_xyz(element) -> tuple[float, float, float] | None:
    try:
        return (float(element.findtext("X") or 0), float(element.findtext("Y") or 0),
                float(element.findtext("Z") or 0))
    except ValueError:
        return None


def triple(value) -> tuple[float, float, float] | None:
    if not isinstance(value, list) or len(value) < 3:
        return None
    try:
        return (float(value[0]), float(value[1]), float(value[2]))
    except (TypeError, ValueError):
        return None


def unique(things: dict[str, Thing], path: str) -> str:
    """A path that is already taken gets a #2, #3 ... like the Studio parts export does."""
    if path not in things:
        return path
    at = 2
    while "%s#%d" % (path, at) in things:
        at += 1
    return "%s#%d" % (path, at)


# ------------------------------------------------------------------ binary place

class Cursor:
    def __init__(self, data: bytes, what: str):
        self.data = data
        self.at = 0
        self.what = what

    def take(self, count: int) -> bytes:
        if self.at + count > len(self.data):
            raise Unreadable("%s runs past its %d bytes at %d"
                             % (self.what, len(self.data), self.at))
        held = self.data[self.at:self.at + count]
        self.at += count
        return held

    def u8(self) -> int:
        return self.take(1)[0]

    def u32(self) -> int:
        return struct.unpack("<I", self.take(4))[0]

    def string(self) -> str:
        return self.take(self.u32()).decode("utf-8", "replace")

    def left(self) -> int:
        return len(self.data) - self.at


def binary_chunks(data: bytes) -> list[tuple[bytes, bytes, int]]:
    if len(data) < 32:
        raise Unreadable("the binary place is shorter than its own header")
    version = struct.unpack_from("<H", data, 14)[0]
    if version != 0:
        raise Unreadable("binary place format version %d is not one this tool reads" % version)
    chunks: list[tuple[bytes, bytes, int]] = []
    offset = 32
    while offset + 16 <= len(data):
        kind = data[offset:offset + 4]
        packed, unpacked = struct.unpack_from("<II", data, offset + 4)
        body = data[offset + 16:offset + 16 + packed]
        if len(body) != packed:
            raise Unreadable("chunk %r is cut short: %d bytes read of %d"
                             % (kind, len(body), packed))
        chunks.append((kind, body, unpacked))
        if kind.startswith(b"END"):
            return chunks
        offset += 16 + packed
    raise Unreadable("the binary place has no END chunk, so it is cut short")


def inflate(chunks: list[tuple[bytes, bytes, int]]) -> dict[int, bytes]:
    """Decompress every chunk that carries data. Returns chunk index -> its bytes."""
    wanted = [(index, body, unpacked) for index, (kind, body, unpacked) in enumerate(chunks)
              if unpacked and body]
    for index, body, unpacked in wanted:
        if body[:4] != ZSTD_MAGIC:
            raise Unreadable("chunk %r is not Zstandard (its first bytes are %r), so it cannot "
                             "be read" % (chunks[index][0], body[:4]))
    blob = b"".join(body for _, body, _ in wanted)
    try:
        import zstandard  # type: ignore
        out = zstandard.ZstdDecompressor().stream_reader(blob).read()  # type: ignore
    except ImportError:
        tool = shutil.which("zstd")
        if not tool:
            raise Unreadable("no zstd decoder on this machine: install zstd or the Python "
                             "package zstandard, or save the place as .rbxlx") from None
        done = subprocess.run([tool, "-d", "-c"], input=blob, capture_output=True)
        if done.returncode != 0:
            raise Unreadable("zstd could not decompress the place: %s"
                             % done.stderr.decode("utf-8", "replace").strip()) from None
        out = done.stdout
    want = sum(unpacked for _, _, unpacked in wanted)
    if len(out) != want:
        raise Unreadable("the decompressed place is %d bytes, but its chunks say %d"
                         % (len(out), want))
    found: dict[int, bytes] = {}
    at = 0
    for index, _, unpacked in wanted:
        found[index] = out[at:at + unpacked]
        at += unpacked
    return found


def untransform(value: int) -> int:
    """Undo Roblox's integer transform: even means positive, odd means negative."""
    return (value >> 1) ^ -(value & 1)


def roblox_float(value: int) -> float:
    """A 32-bit number with the sign bit after the mantissa, as Roblox stores floats."""
    bits = (value >> 1) | ((value & 1) << 31)
    return struct.unpack("<f", struct.pack("<I", bits))[0]


def columns(raw: bytes, width: int, count: int) -> list[bytes]:
    """Undo byte interleaving: each value's bytes are one column of the block."""
    if len(raw) != width * count:
        raise Unreadable("a value block is %d bytes, expected %d" % (len(raw), width * count))
    return [bytes(raw[at * count + index] for at in range(width)) for index in range(count)]


def int32_array(cur: Cursor, count: int, accumulate: bool) -> list[int]:
    out: list[int] = []
    running = 0
    for value in columns(cur.take(4 * count), 4, count):
        held = untransform(int.from_bytes(value, "big", signed=False))
        if accumulate:
            running += held
            out.append(running)
        else:
            out.append(held)
    return out


def float_array(cur: Cursor, count: int) -> list[float]:
    return [roblox_float(int.from_bytes(value, "big", signed=False))
            for value in columns(cur.take(4 * count), 4, count)]


def vector3_array(cur: Cursor, count: int) -> list[tuple[float, float, float]]:
    xs, ys, zs = float_array(cur, count), float_array(cur, count), float_array(cur, count)
    return list(zip(xs, ys, zs))


def string_array(cur: Cursor, count: int) -> list[str]:
    return [cur.string() for _ in range(count)]


def read_binary(path: Path, data: bytes) -> Place:
    chunks = binary_chunks(data)
    bodies = inflate(chunks)
    unread: list[str] = []

    shared: list[str] = []
    for index, (kind, _, _) in enumerate(chunks):
        if kind != b"SSTR" or index not in bodies:
            continue
        cur = Cursor(bodies[index], "SSTR chunk")
        cur.u32()
        for _ in range(cur.u32()):
            cur.take(16)
            shared.append(cur.string())

    instances: dict[int, list] = {}
    by_class: dict[int, list[int]] = {}
    class_names: dict[int, str] = {}
    for index, (kind, _, _) in enumerate(chunks):
        if kind != b"INST" or index not in bodies:
            continue
        cur = Cursor(bodies[index], "INST chunk %d" % index)
        class_id = cur.u32()
        class_name = cur.string()
        service = cur.u8()
        count = cur.u32()
        class_names[class_id] = class_name
        refs = int32_array(cur, count, accumulate=True)
        if service:
            cur.take(count)
        by_class[class_id] = refs
        for ref in refs:
            instances[ref] = [class_name, None, False, None, None, None, None]
        if cur.left():
            unread.append("INST chunk for %s has %d bytes left over"
                          % (class_name, cur.left()))

    def assign(prop: str, class_id: int, values: list) -> None:
        refs = by_class.get(class_id, [])
        if len(refs) != len(values):
            unread.append("%s on %s has %d values for %d instances: it is not read"
                          % (prop, class_names.get(class_id, class_id), len(values), len(refs)))
            return
        for ref, value in zip(refs, values):
            held = instances.get(ref)
            if held is None:
                unread.append("%s names referent %d, which no INST chunk holds" % (prop, ref))
                continue
            if prop == "Name":
                held[1] = value
            elif prop == "CFrame":
                held[2], held[3] = True, value
            elif prop == "Size":
                held[4] = value
            elif prop == "Source":
                held[5] = value
            elif prop == "AttributesSerialize":
                held[6] = value

    for index, (kind, _, _) in enumerate(chunks):
        if kind != b"PROP" or index not in bodies:
            continue
        cur = Cursor(bodies[index], "PROP chunk %d" % index)
        class_id = cur.u32()
        prop = cur.string()
        ptype = cur.u8()
        if prop not in WANTED:
            continue
        refs = by_class.get(class_id, [])
        count = len(refs)
        if prop == "CFrame":
            if ptype != CFRAME:
                unread.append("CFrame is type 0x%02X, not a CFrame: %d values are not read"
                              % (ptype, count))
                continue
            # Each value is its turn ID, then nine floats when the ID is 0x00. The other 23
            # IDs are axis-aligned turns and carry no rotation. The orientation is not needed
            # here, so only its 36 bytes are stepped over.
            for _ in range(count):
                if cur.u8() == 0x00:
                    cur.take(36)
            assign("CFrame", class_id, vector3_array(cur, count))
        elif prop in ("Size", "size"):
            if ptype != VECTOR3:
                # a UDim2 `Size` is a screen box on a GUI object, so this is not a part
                continue
            assign("Size", class_id, vector3_array(cur, count))
        elif ptype == STRING:
            assign(prop, class_id, string_array(cur, count))
        elif ptype == SHARED_STRING:
            idx = int32_array(cur, count, accumulate=False)
            values = []
            for at in idx:
                if 0 <= at < len(shared):
                    values.append(shared[at])
                else:
                    unread.append("%s points at shared string %d, and the SSTR chunk holds %d"
                                  % (prop, at, len(shared)))
                    values.append("")
            assign(prop, class_id, values)
        else:
            unread.append("%s on %s is type 0x%02X: %d values are not read"
                          % (prop, class_names.get(class_id, class_id), ptype, count))
            continue
        if cur.left():
            unread.append("%s on %s has %d bytes left over"
                          % (prop, class_names.get(class_id, class_id), cur.left()))

    parents: dict[int, int] = {}
    for index, (kind, _, _) in enumerate(chunks):
        if kind != b"PRNT" or index not in bodies:
            continue
        cur = Cursor(bodies[index], "PRNT chunk")
        cur.u8()
        count = cur.u32()
        children = int32_array(cur, count, accumulate=True)
        holders = int32_array(cur, count, accumulate=True)
        for child, parent in zip(children, holders):
            parents[child] = parent

    things: dict[str, Thing] = {}
    path_of: dict[int, str] = {}

    def path_to(ref: int, guard: int = 0) -> str:
        if ref in path_of:
            return path_of[ref]
        if guard > 256:
            unread.append("the parent chain of referent %d is deeper than 256" % ref)
            return "?"
        held = instances[ref]
        parent = parents.get(ref, -1)
        upper = "" if parent not in instances else path_to(parent, guard + 1) + "."
        full = unique(things, upper + (held[1] or held[0]))
        path_of[ref] = full
        return full

    for ref in sorted(instances):
        cls, name = instances[ref][0], instances[ref][1]
        if name is None:
            name = "%s_%d" % (cls, ref)
            unread.append("referent %d has no Name property; it is shown as %s" % (ref, name))
        full = path_to(ref)
        thing = Thing(full, cls)
        thing.pos = instances[ref][3]
        thing.size = instances[ref][4]
        thing.part = thing.pos is not None and thing.size is not None
        thing.source = instances[ref][5]
        thing.attributes = instances[ref][6]
        things[full] = thing

    return Place(path, "binary place", things, unread)


# ------------------------------------------------------------------ comparing

def far(a, b) -> float:
    return math.sqrt(sum((float(a[i]) - float(b[i])) ** 2 for i in range(3)))


def digest(text: str | None) -> str | None:
    return None if text is None else hashlib.sha256(text.encode("utf-8")).hexdigest()


def change_word(before: str | None, after: str | None) -> str:
    if before is None:
        return "added"
    if after is None:
        return "removed"
    return "text changed"


def compare(old: Place, new: Place) -> dict:
    added, removed = [], []
    moved, resized, swapped = [], [], []
    scripts, attributes = [], []
    for path, thing in new.things.items():
        if path not in old.things:
            added.append(thing)
            if thing.source is not None:
                scripts.append((path, "added"))
            if thing.attributes is not None:
                attributes.append((path, "added"))
            continue
        before = old.things[path]
        if before.cls != thing.cls:
            swapped.append((path, before.cls, thing.cls))
        if thing.part and before.part:
            if thing.pos and before.pos and far(before.pos, thing.pos) > MOVE:
                moved.append((path, far(before.pos, thing.pos)))
            if thing.size and before.size and far(before.size, thing.size) > RESIZE:
                resized.append((path, before.size, thing.size))
        if digest(before.source) != digest(thing.source):
            scripts.append((path, change_word(before.source, thing.source)))
        if digest(before.attributes) != digest(thing.attributes):
            attributes.append((path, change_word(before.attributes, thing.attributes)))
    for path, thing in old.things.items():
        if path in new.things:
            continue
        removed.append(thing)
        if thing.source is not None:
            scripts.append((path, "removed with its instance"))
        if thing.attributes is not None:
            attributes.append((path, "removed with its instance"))
    return {"added": sorted(added, key=lambda t: t.path),
            "removed": sorted(removed, key=lambda t: t.path),
            "moved": sorted(moved), "resized": sorted(resized), "swapped": sorted(swapped),
            "scripts": sorted(scripts), "attributes": sorted(attributes)}


def show(point: tuple[float, float, float] | None) -> str:
    return "at ?, ?, ?" if point is None else "at %.1f, %.1f, %.1f" % point


def list_rows(title: str, rows: list[str], limit: int) -> None:
    print("%s: %d" % (title, len(rows)))
    for line in rows[:limit]:
        print("  " + line)
    if len(rows) > limit:
        print("  ... and %d more" % (len(rows) - limit))


def main() -> int:
    parser = argparse.ArgumentParser(description="Diff two place files and print what changed.")
    parser.add_argument("before", help="the older place file")
    parser.add_argument("after", help="the newer place file")
    parser.add_argument("--limit", type=int, default=10, help="names to print per list")
    args = parser.parse_args()

    try:
        old = read_place(Path(args.before))
        new = read_place(Path(args.after))
    except Unreadable as error:
        print("place_diff: %s" % error, file=sys.stderr)
        return 1

    for name, place in (("before", old), ("after", new)):
        print("%-7s%s  %s, %d instances, %d parts"
              % (name.upper() + ":", place.path, place.kind, len(place.things), place.parts))
    for name, place in (("before", old), ("after", new)):
        for note in place.unread:
            print("UNREAD %s: %s" % (name, note))

    result = compare(old, new)
    list_rows("parts added", ["%s (%s %s)" % (t.path, t.cls, show(t.pos))
                              for t in result["added"]], args.limit)
    list_rows("parts removed", ["%s (%s)" % (t.path, t.cls) for t in result["removed"]], args.limit)
    list_rows("parts moved", ["%s %.2f studs" % (path, length)
                              for path, length in result["moved"]], args.limit)
    list_rows("parts resized", ["%s %.2f x %.2f x %.2f -> %.2f x %.2f x %.2f"
                                % (path, *before, *after)
                                for path, before, after in result["resized"]], args.limit)
    list_rows("scripts changed", ["%s (%s)" % (path, word) for path, word in result["scripts"]],
              args.limit)
    list_rows("attributes changed", ["%s (%s)" % (path, word)
                                     for path, word in result["attributes"]], args.limit)
    list_rows("class changed", ["%s %s -> %s" % row for row in result["swapped"]], args.limit)

    unread = old.unread + new.unread
    changed = sum(len(result[key]) for key in ("added", "removed", "moved", "resized", "swapped",
                                               "scripts", "attributes"))
    print("unread: %d" % len(unread))
    if unread:
        print("VERDICT: INCOMPLETE - something could not be read, so this diff is not the whole "
              "story. Read each UNREAD line above.")
        return 3
    if not changed:
        print("nothing changed")
        return 0
    print("VERDICT: %d change%s, every one read" % (changed, "" if changed == 1 else "s"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
