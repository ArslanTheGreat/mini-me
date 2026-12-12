"""Gates for the Blender pipeline: the cookbook pages, the generated doc, the standard.

These tests do not import bpy (it is only inside Blender). They read the files as text, which is
enough to catch a page with no timing, a page the doc forgot, or a library key that was
renamed in one place and not the other.
"""
import os
import re
import unittest
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COOK = os.path.join(ROOT, 'scripts', 'blender', 'cookbook')
DOC = os.path.join(ROOT, 'docs', 'blender-cookbook.md')
STANDARD = os.path.join(ROOT, 'docs', 'blender-standard.md')
MATERIALS = os.path.join(ROOT, 'scripts', 'blender', 'materials.py')

REQUIRED = (
    '01_bmesh_loops.py', '02_bevel_weighted.py', '03_inset.py', '04_loop_cut.py',
    '05_extrude_normals.py', '06_bridge_loops.py', '07_boolean_cleanup.py', '08_solidify.py',
    '09_shrinkwrap.py', '10_simple_deform.py', '11_array.py', '12_mirror.py',
    '13_displace_texture.py', '14_gn_scatter.py', '15_curve_ropes.py', '16_lathe_post.py',
    '17_loft_blade.py', '18_decimate_lod.py', '19_uv_unwrap.py', '20_vertex_colours.py',
    '21_multi_material_join.py', '22_roblox_export.py',
)

MEASURED = re.compile(r'Measured on a 10k-face mesh: fast [0-9.]+ s, slow [0-9.]+ s\.')


class CookbookTest(unittest.TestCase):
    def test_every_technique_from_the_brief_has_a_page(self) -> None:
        pages = sorted(n for n in os.listdir(COOK) if re.match(r'^\d\d_.*\.py$', n))
        self.assertEqual(pages, list(REQUIRED))

    def test_each_page_has_the_four_sections_and_a_measured_number(self) -> None:
        for name in REQUIRED:
            text = open(os.path.join(COOK, name), encoding='utf-8').read()
            for section in ('What it is for:', 'Fast way:', 'Slow way to avoid:'):
                self.assertIn(section, text, name + ' is missing ' + section)
            self.assertTrue(MEASURED.search(text), name + ' has no measured timing')

    def test_each_page_has_demo_and_is_importable_by_path(self) -> None:
        for name in REQUIRED:
            text = open(os.path.join(COOK, name), encoding='utf-8').read()
            self.assertIn('def fast(', text, name)
            self.assertIn('def slow(', text, name)
            self.assertIn('def demo(', text, name)
            self.assertIn('_common.measure(', text, name)

    def test_the_doc_is_generated_from_every_page(self) -> None:
        doc = Path(DOC).read_text(encoding='utf-8')
        for name in REQUIRED:
            self.assertIn('scripts/blender/cookbook/' + name, doc)
        self.assertIn('| technique | triangles | fast route | slow route | slow / fast |', doc)


class MaterialsTest(unittest.TestCase):
    def test_the_library_has_the_eight_looks(self) -> None:
        text = Path(MATERIALS).read_text(encoding='utf-8')
        for key in ('forged_iron', 'dark_oak', 'leather', 'gilt_brass', 'salted_rope',
                    'cave_rock', 'gem_crystal', 'cloth'):
            self.assertIn('"%s": dict(' % key, text, key)

    def test_each_look_has_colour_roughness_metallic_and_bump(self) -> None:
        text = Path(MATERIALS).read_text(encoding='utf-8')
        for field in ('base=', 'second=', 'metallic=', 'rough=', 'wear=', 'scale=', 'bump='):
            self.assertGreaterEqual(text.count(field), 8, field)

    def test_edge_wear_and_grime_are_in_the_graph(self) -> None:
        text = Path(MATERIALS).read_text(encoding='utf-8')
        self.assertIn('Pointiness', text)
        self.assertIn('ShaderNodeAmbientOcclusion', text)
        self.assertIn('ShaderNodeTexGradient', text)

    def test_bake_writes_three_maps_and_packs_them(self) -> None:
        text = Path(MATERIALS).read_text(encoding='utf-8')
        for kind in ('base', 'rough', 'normal'):
            self.assertIn('"%s"' % kind, text)
        self.assertIn('Non-Color', text)


class StandardTest(unittest.TestCase):
    def test_the_standard_states_budget_blockout_uv_bake_lod_and_origin(self) -> None:
        text = Path(STANDARD).read_text(encoding='utf-8')
        for phrase in ('triangle budget', 'Blockout', 'Edge loops', 'UVs inside 0-1',
                       'Bake normal and AO', 'LODs at about 50% and 25%',
                       'origin at ground level', 'three weakest things'):
            self.assertIn(phrase, text, phrase)


if __name__ == '__main__':
    unittest.main()
