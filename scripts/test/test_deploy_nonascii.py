"""Non-ASCII on the wire (pass 167): a middle dot and an em dash must land byte for byte, and a corrupted
copy in the place must be named, with the character and its position, not silently mismatched."""

from __future__ import annotations

import inspect
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import deploy  # noqa: E402

SOURCE = 'local a = "RARE ORE  \u00b7  GRADE"\nlocal b = "an \u2014 dash"\n'


def lua_decode(literal: str) -> bytes:
    """Decode a Luau double-quoted string the way the engine does: a decimal escape is one byte."""
    assert literal.startswith('"') and literal.endswith('"')
    text, out = literal[1:-1], bytearray()
    i = 0
    while i < len(text):
        if text[i] == "\\" and i + 3 < len(text) and text[i + 1:i + 4].isdigit():
            out.append(int(text[i + 1:i + 4]))
            i += 4
        else:
            out.append(ord(text[i]))
            i += 1
    return bytes(out)


def first_fault(expected: str, got: str) -> str | None:
    """The mirror of the check inside push_one: name the byte and where it sits."""
    want, have = expected.encode("utf-8"), got.encode("utf-8")
    for index in range(min(len(want), len(have))):
        if want[index] != have[index]:
            return f"byte {index + 1}: expected U+{want[index]:04X}, place has U+{have[index]:04X}"
    if len(want) != len(have):
        return f"length {len(want)} expected, place has {len(have)}"
    return None


class NonAsciiTest(unittest.TestCase):
    def test_a_middle_dot_and_an_em_dash_land_byte_for_byte(self) -> None:
        literal = deploy.escaped(SOURCE)
        self.assertTrue(all(ord(c) < 128 for c in literal), "the request must be pure ASCII")
        wire = lua_decode(literal)
        self.assertEqual(SOURCE.encode("utf-8"), wire, "the bytes must survive the wire")
        self.assertIn(bytes([0xC2, 0xB7]), wire, "the middle dot is two UTF-8 bytes")
        self.assertIn(bytes([0xE2, 0x80, 0x94]), wire, "the em dash is three UTF-8 bytes")
        self.assertNotIn("\u00b7", literal, "the middle dot is never sent literally")
        self.assertNotIn("\u2014", literal, "the em dash is never sent literally")

    def test_the_push_verifies_the_true_text_not_the_escaped_one(self) -> None:
        text = inspect.getsource(deploy.push_one)
        self.assertIn("local got = s.Source", text, "the push must read the source back")
        self.assertIn("FAULT %s at byte %d", text, "a byte fault must be named")
        self.assertIn("string.byte(got, i) ~= string.byte(expected, i)", text)
        self.assertIn("local expected = ", text)
        self.assertNotIn("long_string(source)", text, "the long string is the fault that wrote bytes twice")

    def test_a_corrupted_copy_in_the_place_names_the_character(self) -> None:
        corrupted = SOURCE.replace("\u00b7", "\u00c2\u00b7")  # what the place held: Â·
        fault = first_fault(SOURCE, corrupted)
        self.assertIsNotNone(fault)
        self.assertIn("byte 22", fault, "where it sits")
        self.assertIn("U+00C2", fault, "the stray byte is named")
        self.assertIn("place has U+00C3", fault, "and the byte the place had instead")


if __name__ == "__main__":
    unittest.main()
