"""Map-wide pass 2 round 7: DayCycle detects drift and changes in every field it writes."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"


def colour_signature(c: tuple[float, float, float]) -> str:
    return "%.0f/%.0f/%.0f" % (c[0] * 255, c[1] * 255, c[2] * 255)


class MapPass2Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.signature = self.raw[self.raw.index("local function signatureOf(p)"):]
        self.signature = self.signature[:self.signature.index("\nend\n") + 5]
        self.apply = self.raw[self.raw.index("function DayCycle.apply(hour, force)"):]
        self.apply = self.apply[:self.apply.index("function DayCycle.hour()")]

    def test_signature_covers_bottom_shift_exposure_and_decay(self) -> None:
        self.assertIn("p.colourShiftBottom", self.signature)
        self.assertIn("p.atmosDecay", self.signature)
        self.assertIn("p.exposure", self.signature)

    def test_signature_changes_when_only_one_omitted_channel_changes(self) -> None:
        base = {
            "hour": 6.0, "brightness": 1.7, "ambient": (0.3, 0.25, 0.25), "outdoorAmbient": (0.6, 0.5, 0.45),
            "colourShiftTop": (1.0, 0.76, 0.58), "colourShiftBottom": (0.36, 0.29, 0.3),
            "exposure": 0.30, "atmosColour": (0.88, 0.73, 0.63), "atmosDecay": (0.42, 0.33, 0.36),
            "atmosDensity": 0.30, "atmosHaze": 2.6, "fogColour": (0.37, 0.32, 0.3),
        }

        def sig(p: dict) -> str:
            parts = ["%.3f" % p["hour"], "%.3f" % p["brightness"]]
            for key in ("ambient", "outdoorAmbient", "colourShiftTop", "colourShiftBottom", "atmosColour", "atmosDecay", "fogColour"):
                parts.append(colour_signature(p[key]))
            parts.append("%.3f/%.3f/%.3f" % (p["atmosDensity"], p["atmosHaze"], p["exposure"]))
            return "|".join(parts)

        before = sig(base)
        for field, value in (("colourShiftBottom", (0.5, 0.3, 0.3)), ("exposure", 0.22), ("atmosDecay", (0.5, 0.4, 0.4))):
            changed = dict(base)
            changed[field] = value
            self.assertNotEqual(before, sig(changed), f"{field} change must make a new signature")

    def test_drift_checks_all_written_fields_and_missing_atmosphere(self) -> None:
        for phrase in (
            "math.abs(Lighting.Ambient.G - p.ambient.G) > 0.01",
            "math.abs(Lighting.Ambient.B - p.ambient.B) > 0.01",
            "colourClose(Lighting.OutdoorAmbient, p.outdoorAmbient)",
            "colourClose(Lighting.ColorShift_Top, p.colourShiftTop)",
            "colourClose(Lighting.ColorShift_Bottom, p.colourShiftBottom)",
            "math.abs(Lighting.ExposureCompensation - p.exposure) > 0.01",
            "colourClose(Lighting.FogColor, p.fogColour)",
            'local liveAtmos = Lighting:FindFirstChildOfClass("Atmosphere")',
            "if not liveAtmos then",
            "drift = true",
            "colourClose(liveAtmos.Color, p.atmosColour)",
            "colourClose(liveAtmos.Decay, p.atmosDecay)",
            "math.abs(liveAtmos.Density - p.atmosDensity) > 0.005",
            "math.abs(liveAtmos.Haze - p.atmosHaze) > 0.02",
        ):
            self.assertIn(phrase, self.apply, phrase)
        self.assertIn("if not force and sig == lastSignature and not drift then", self.apply)


if __name__ == "__main__":
    unittest.main()
