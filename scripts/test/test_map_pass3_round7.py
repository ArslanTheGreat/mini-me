"""Pass 3 round 7: map arrivals use the door's teleport data and stand in front of the pair."""

from __future__ import annotations

import math
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
DOORS = SRC / "server" / "TravelDoors.luau"


def block(src: str, key: str, next_key: str) -> str:
    start = src.index(f"[Places.{key}] = {{")
    if next_key:
        end = src.index(f"[Places.{next_key}] = {{", start)
    else:
        end = src.index("\n\t},", start)
    return src[start:end]


class MapPass3Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.src = DOORS.read_text(encoding="utf-8")
        self.hollow = block(self.src, "HollowLanterns", "LostMeridian")
        self.meridian = block(self.src, "LostMeridian", "")
        self.wellmouth = self.src[self.src.index("[Places.Wellmouth] = {"):
                                    self.src.index("[Places.HollowLanterns] = {")]

    def test_each_map_arrives_in_front_of_the_pair_and_keeps_a_way_back(self) -> None:
        for name, part in (("HollowLanterns", self.hollow), ("LostMeridian", self.meridian)):
            self.assertEqual("Vector3.new(0, 0.6, 0)", re.search(r"arrival = (Vector3\.new\([^)]*\))", part).group(1), name)
            self.assertEqual("Vector3.new(0, 0.6, 4)", re.search(r"lookAt = (Vector3\.new\([^)]*\))", part).group(1), name)
            self.assertIn('key = "Wellmouth"', part, f"{name} has no door back to the village")
            self.assertIn('key = "LostMeridian"' if name == "HollowLanterns" else 'key = "HollowLanterns"', part)
        self.assertNotIn("arrival =", self.wellmouth, "the village keeps its own spawn")

        def front(yaw_deg: float) -> tuple[float, float, float]:
            # Door local front is -Z; yaw turns it about Y for the map pair.
            a = math.radians(yaw_deg)
            return (-math.sin(a), 0.0, -math.cos(a))

        def behind(door_xz: tuple[float, float], point_xz: tuple[float, float], yaw_deg: float) -> float:
            fx, fy, fz = front(yaw_deg)
            dx, dz = point_xz[0] - door_xz[0], point_xz[1] - door_xz[1]
            return dx * fx + dz * fz

        # The old Hollow Lanterns survey placed the SpawnLocation at z 10; from z 10 a player is
        # behind both doors at z 4 and cannot read the sign faces. The new arrival z 0 is in front.
        self.assertLess(behind((0, 4), (0, 10), 0), 0.0)
        self.assertGreater(behind((-7, 4), (0, 0), 0), 0.0)
        self.assertGreater(behind((7, 4), (0, 0), 0), 0.0)

    def test_arrival_reads_join_data_and_places_only_the_root(self) -> None:
        self.assertIn("return player:GetJoinData()", self.src)
        self.assertIn('player:SetAttribute("BETA_ArrivalFrom", from)', self.src)
        self.assertIn('player:SetAttribute("BETA_ArrivalDoor", doorKey)', self.src)
        self.assertIn("player.CharacterAdded:Connect(arrived)", self.src)
        self.assertIn("for _, player in ipairs(Players:GetPlayers()) do", self.src)
        arrival = self.src[self.src.index("local function placeOnArrival"):self.src.index("local function watchArrival")]
        self.assertIn("root.AssemblyLinearVelocity = Vector3.zero", arrival)
        self.assertIn("root.CFrame = CFrame.lookAt(at, look)", arrival)
        self.assertIn("groundAt(p.X, p.Z, p.Y, char)", arrival)
        self.assertNotIn("Motor6D", arrival, "the body rig is not touched")
        self.assertNotIn(".C0", arrival)
        self.assertNotIn("Humanoid", arrival.replace("HumanoidRootPart", ""))

    def test_teleport_data_names_the_door_the_destination_reads(self) -> None:
        self.assertIn("options:SetTeleportData({ from = game.PlaceId, door = key })", self.src)  # map pass 28 changed optionsFor to a guarded key
        for destination in ("Wellmouth", "HollowLanterns", "LostMeridian"):
            self.assertIn(f'key = "{destination}"', self.src)
        self.assertIn("type(tele.door) == \"string\"", self.src)
        self.assertIn("from = sourceId(from)", self.src)


if __name__ == "__main__":
    unittest.main()
