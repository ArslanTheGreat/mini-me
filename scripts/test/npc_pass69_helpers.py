"""Helpers for NPC audit pass 69 (TEST ONLY)."""
from __future__ import annotations

import shutil
import sys
import unittest
from pathlib import Path

from npc_pass63_helpers import ROOT, read

DIFF_51 = [
    ("test_npc_pass1", "NpcPass1Headless", "test_people_build_stand_idle_and_walk_in_luau"),
    ("test_npc_pass1_round10", "NpcPass1Round10", "test_people_idle_is_c0_only"),
    ("test_npc_pass1_round11", "NpcPass1Round11", "test_walker_guards_and_c0_gait"),
    ("test_npc_pass22_round09", "NpcPass22Round09", "test_heartbeat_player_position_pcall"),
    ("test_npc_pass22_round12", "NpcPass22Round12", "test_heartbeat_moveto_pcall"),
    ("test_npc_pass23_round10", "NpcPass23Round10", "test_second_press_close_pcall"),
    ("test_npc_pass23_round15", "NpcPass23Round15", "test_idle_root_parent_pcall"),
    ("test_npc_pass23_round16", "NpcPass23Round16", "test_stuck_teleport_cframe_pcall"),
    ("test_npc_pass23_round17", "NpcPass23Round17", "test_heartbeat_character_pcall"),
    ("test_npc_pass2_round03", "NpcPass2Round03", "test_idle_head_yaw_axis_and_offset"),
    ("test_npc_pass2_round04", "NpcPass2Round04", "test_walk_gait_pitch_axis"),
    ("test_npc_pass2_round05", "NpcPass2Round05", "test_walker_pauses_for_nearby_player"),
    ("test_npc_pass3_round05", "NpcPass3Round05", "test_resume_after_pause"),
    ("test_npc_pass3_round06", "NpcPass3Round06", "test_vertical_pause_gate"),
    ("test_npc_pass3_round07", "NpcPass3Round07", "test_stride_scales_with_speed"),
    ("test_npc_pass3_round08", "NpcPass3Round08", "test_waypoint_radius"),
    ("test_npc_pass4_round02", "NpcPass4Round02", "test_idle_blink"),
    ("test_npc_pass4_round03", "NpcPass4Round03", "test_idle_weight_shift"),
    ("test_npc_pass4_round04", "NpcPass4Round04", "test_ambient_idle_look"),
    ("test_npc_pass4_round05", "NpcPass4Round05", "test_walk_head_bob"),
    ("test_npc_pass4_round07", "NpcPass4Round07", "test_waypoint_rest"),
    ("test_npc_pass4_round13", "NpcPass4Round13", "test_stander_turn_level_gate"),
    ("test_npc_pass4_round15", "NpcPass4Round15", "test_walk_blink"),
    ("test_npc_pass4_round16", "NpcPass4Round16", "test_close_clears_last_line"),
    ("test_npc_pass5_round06", "NpcPass5Round06", "test_double_blink"),
    ("test_npc_pass5_round07", "NpcPass5Round07", "test_idle_attentive_still"),
    ("test_npc_pass5_round08", "NpcPass5Round08", "test_walk_bob_speed"),
    ("test_npc_pass5_round09", "NpcPass5Round09", "test_area_scan_range"),
    ("test_npc_pass5_round10", "NpcPass5Round10", "test_walk_shoulder_roll"),
    ("test_npc_pass6_round04", "NpcPass6Round04", "test_breath_role"),
    ("test_npc_pass6_round05", "NpcPass6Round05", "test_paused_stride_still"),
    ("test_npc_pass6_round06", "NpcPass6Round06", "test_walk_root_roll"),
    ("test_npc_pass6_round07", "NpcPass6Round07", "test_shoulder_speed"),
    ("test_npc_pass6_round08", "NpcPass6Round08", "test_sway_area"),
    ("test_npc_pass6_round10", "NpcPass6Round10", "test_stuck_dt"),
    ("test_npc_pass7_round04", "NpcPass7Round04", "test_attentive_breath"),
    ("test_npc_pass7_round05", "NpcPass7Round05", "test_paused_looks_at_player"),
    ("test_npc_pass7_round06", "NpcPass7Round06", "test_walker_separation"),
    ("test_npc_pass7_round07", "NpcPass7Round07", "test_nudge_reset"),
    ("test_npc_pass7_round11", "NpcPass7Round11", "test_start_keeps_state"),
    ("test_npc_pass7_round13", "NpcPass7Round13", "test_talk_hold_attr"),
    ("test_npc_pass7_round14", "NpcPass7Round14", "test_people_honours_hold"),
    ("test_npc_pass7_round17", "NpcPass7Round17", "test_long_name"),
    ("test_npc_pass8_round04", "NpcPass8Round04", "test_waypoint_resets_nudges"),
    ("test_npc_pass8_round05", "NpcPass8Round05", "test_rest_turns_to_player"),
    ("test_npc_pass8_round06", "NpcPass8Round06", "test_nonfinite_hold"),
    ("test_npc_pass8_round07", "NpcPass8Round07", "test_equal_name_walkers"),
    ("test_npc_pass8_round08", "NpcPass8Round08", "test_player_leaving_clears"),
    ("test_npc_pass8_round09", "NpcPass8Round09", "test_switch_speaker_clears_old"),
    ("test_npc_pass9_round04", "NpcPass9Round04", "test_bad_player_root_skipped"),
    ("test_npc_pass9_round05", "NpcPass9Round05", "test_idle_missing_root"),
]

PEOPLE_44 = [row for row in DIFF_51 if row[0] not in {
    "test_npc_pass23_round10", "test_npc_pass4_round16", "test_npc_pass7_round11",
    "test_npc_pass7_round13", "test_npc_pass8_round08", "test_npc_pass8_round09",
    "test_npc_pass7_round17",
}]
NPCTALK_6 = [row for row in DIFF_51 if row[0] in {
    "test_npc_pass23_round10", "test_npc_pass4_round16", "test_npc_pass7_round11",
    "test_npc_pass7_round13", "test_npc_pass8_round08", "test_npc_pass8_round09",
}]
TALKBOX_1 = [row for row in DIFF_51 if row[0] == "test_npc_pass7_round17"]


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau",
                      ROOT / ".tools" / "luau.exe", ROOT / ".tools" / "dl" / "luau" / "luau.exe"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def run_cases(cases) -> dict:
    suite = unittest.TestSuite()
    loader = unittest.TestLoader()
    for module_name, class_name, method in cases:
        module = __import__("scripts.test." + module_name, fromlist=[class_name])
        cls = getattr(module, class_name)
        suite.addTests(loader.loadTestsFromName(method, cls))
    result = unittest.TestResult()
    suite.run(result)
    return {
        "ran": result.testsRun,
        "skipped": len(result.skipped),
        "failures": [str(t) for t, _ in result.failures],
        "errors": [str(t) for t, _ in result.errors],
    }


def run_all_51() -> dict:
    return run_cases(DIFF_51)


def people_mock_text() -> str:
    return read("scripts/test/npc_v794_helpers.py")


def cmd(name: str, cases) -> dict:
    return run_cases(cases)
