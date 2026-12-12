"""Tests for tools/place_manifest.py: the path matcher, the shared list and the diff."""
import importlib.util
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# tools/place_manifest.py imports its neighbour truth_check, which only resolves when the tool
# runs as a script; a bare import needs that folder on the path first.
sys.path.insert(0, os.path.join(ROOT, 'tools'))
SPEC = importlib.util.spec_from_file_location('place_manifest', os.path.join(ROOT, 'tools', 'place_manifest.py'))
pm = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pm)


class MatchesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.entries = {
            'Workspace/HG_TravelDoors': {},
            'Workspace/HG_TravelDoors/Door_Wellmouth': {},
            'Workspace/HG_Warp_W02_To_W01': {},
            'Workspace/HG_Warps/HG_Warp_W03_To_Town': {},
            'ServerScriptService/HG_Warp': {},
        }

    def test_a_plain_path_is_looked_for_exactly(self) -> None:
        self.assertEqual(pm.matches(self.entries, 'ServerScriptService/HG_Warp'), ['ServerScriptService/HG_Warp'])
        self.assertEqual(pm.matches(self.entries, 'ServerScriptService/Nope'), [])

    def test_a_star_matches_the_rest_of_one_name(self) -> None:
        self.assertEqual(len(pm.matches(self.entries, 'Workspace/HG_TravelDoors/Door_*')), 1)

    def test_a_double_star_finds_a_pad_loose_or_in_a_folder(self) -> None:
        hits = pm.matches(self.entries, 'Workspace/**/HG_Warp_*')
        self.assertIn('Workspace/HG_Warp_W02_To_W01', hits)
        self.assertIn('Workspace/HG_Warps/HG_Warp_W03_To_Town', hits)

    def test_a_star_does_not_cross_a_slash(self) -> None:
        self.assertEqual(pm.matches(self.entries, 'Workspace/HG_Warp_*'),
                         ['Workspace/HG_Warp_W02_To_W01'])


class SharedListTest(unittest.TestCase):
    def test_the_shared_list_holds_both_sides(self) -> None:
        data = json.load(open(os.path.join(ROOT, 'manifests', 'SHARED.json'), encoding='utf-8'))
        self.assertIn('Workspace/HG_TravelDoors', data['ours'])
        self.assertIn('ServerScriptService/TravelDoors', data['ours'])
        self.assertIn('StarterPlayer/StarterPlayerScripts/TravelDoorsClient', data['ours'])
        self.assertIn('ReplicatedStorage/Shared/Config', data['ours'])
        self.assertIn('Workspace/HG_Ores', data['boofy'])
        self.assertIn('ServerScriptService/NeckGuard', data['boofy'])
        self.assertIn('Workspace/**/HG_Warp_*', data['boofy'])

    def test_wanted_reads_ours_then_boofy(self) -> None:
        paths = pm.wanted(os.path.join(ROOT, 'manifests', 'SHARED.json'))
        self.assertEqual(len(paths), 6 + 8)
        self.assertEqual(paths[0], 'Workspace/HG_TravelDoors')


class DiffTest(unittest.TestCase):
    def write(self, data: dict) -> str:
        handle, path = tempfile.mkstemp(suffix='.json')
        with os.fdopen(handle, 'w', encoding='utf-8') as f:
            json.dump(data, f)
        return path

    def test_a_lost_door_is_named_and_the_tool_fails(self) -> None:
        before = {'place_id': '1', 'instances': {'Workspace/HG_TravelDoors': {'source_bytes': None},
                                                 'ServerScriptService/TravelDoors': {'source_bytes': 14111}}}
        after = {'place_id': '1', 'instances': {'ServerScriptService/TravelDoors': {'source_bytes': 14111}}}
        b, a = self.write(before), self.write(after)
        try:
            self.assertEqual(pm.cmd_diff([b, a]), 1)
        finally:
            os.unlink(b)
            os.unlink(a)

    def test_nothing_lost_passes(self) -> None:
        same = {'place_id': '1', 'instances': {'Workspace/HG_TravelDoors': {'source_bytes': None}}}
        b, a = self.write(same), self.write(same)
        try:
            self.assertEqual(pm.cmd_diff([b, a]), 0)
        finally:
            os.unlink(b)
            os.unlink(a)


if __name__ == '__main__':
    unittest.main()
