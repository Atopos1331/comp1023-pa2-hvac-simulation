import os.path
import sys
import importlib

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
from core import FloorMap
from core.state.floor_map import get_conductivity_mask as student_get_conductivity_mask
from sample_modules.core import FloorMap as SampleFloorMap
from test_support import run_testcases_broadcasting


student_floor_map_module = importlib.import_module("core.state.floor_map")


def make_large_map(rows, cols, row_period, col_period):
    lines = []
    for r in range(rows):
        chars = []
        for c in range(cols):
            if r % row_period == 0:
                chars.append('@')
            elif c % col_period == 0:
                chars.append('#')
            elif r % row_period == row_period - 1 and c % col_period == col_period - 1:
                chars.append('*')
            else:
                chars.append(chr(ord('A') + (r // row_period + c // col_period) % 26))
        lines.append(''.join(chars))
    return '\n'.join(lines) + '\n'


def make_toggle_positions(map_text, stride):
    toggles = []
    for r, line in enumerate(map_text.strip().splitlines()):
        for c, ch in enumerate(line):
            if ch == '*' and len(toggles) % stride == 0:
                toggles.append((r, c))
    return toggles


def test(student_floor_map, sample_floor_map, toggle_doors=None, is_student=True):
    floor_map = student_floor_map if is_student else sample_floor_map
    if toggle_doors:
        for row, col in toggle_doors:
            floor_map.toggle_door(row, col)
    return floor_map.get_conductivity_mask()


def check_correctness(result_student, result_sample):
    return np.isclose(result_student, result_sample).all()


_MAP_1 = make_large_map(76, 93, 9, 3)
_MAP_2 = make_large_map(186, 223, 5, 7)
_MAP_3 = make_large_map(330, 330, 9, 8)
_MAP_4 = make_large_map(48, 60, 6, 5)
_MAP_5 = make_large_map(72, 88, 7, 6)
_MAP_6 = make_large_map(96, 120, 8, 7)
_MAP_7 = make_large_map(128, 160, 9, 8)
_MAP_8 = make_large_map(160, 192, 10, 9)
_MAP_9 = make_large_map(224, 256, 11, 10)
_MAP_10 = make_large_map(280, 300, 12, 11)


testcases = [
    {
        'student_floor_map': FloorMap(_MAP_1, auto_assign_room_types=False, auto_check_doors=False),
        'sample_floor_map': SampleFloorMap(_MAP_1, auto_assign_room_types=False, auto_check_doors=False),
        'toggle_doors': make_toggle_positions(_MAP_1, 4),
    },
    {
        'student_floor_map': FloorMap(_MAP_2, auto_assign_room_types=False, auto_check_doors=False),
        'sample_floor_map': SampleFloorMap(_MAP_2, auto_assign_room_types=False, auto_check_doors=False),
        'toggle_doors': make_toggle_positions(_MAP_2, 3),
    },
    {
        'student_floor_map': FloorMap(_MAP_3, auto_assign_room_types=False, auto_check_doors=False),
        'sample_floor_map': SampleFloorMap(_MAP_3, auto_assign_room_types=False, auto_check_doors=False),
        'toggle_doors': make_toggle_positions(_MAP_3, 2),
    },
    {
        'student_floor_map': FloorMap(_MAP_4, auto_assign_room_types=False, auto_check_doors=False),
        'sample_floor_map': SampleFloorMap(_MAP_4, auto_assign_room_types=False, auto_check_doors=False),
        'toggle_doors': make_toggle_positions(_MAP_4, 1),
    },
    {
        'student_floor_map': FloorMap(_MAP_5, auto_assign_room_types=False, auto_check_doors=False),
        'sample_floor_map': SampleFloorMap(_MAP_5, auto_assign_room_types=False, auto_check_doors=False),
        'toggle_doors': make_toggle_positions(_MAP_5, 2),
    },
    {
        'student_floor_map': FloorMap(_MAP_6, auto_assign_room_types=False, auto_check_doors=False),
        'sample_floor_map': SampleFloorMap(_MAP_6, auto_assign_room_types=False, auto_check_doors=False),
        'toggle_doors': make_toggle_positions(_MAP_6, 3),
    },
    {
        'student_floor_map': FloorMap(_MAP_7, auto_assign_room_types=False, auto_check_doors=False),
        'sample_floor_map': SampleFloorMap(_MAP_7, auto_assign_room_types=False, auto_check_doors=False),
        'toggle_doors': make_toggle_positions(_MAP_7, 4),
    },
    {
        'student_floor_map': FloorMap(_MAP_8, auto_assign_room_types=False, auto_check_doors=False),
        'sample_floor_map': SampleFloorMap(_MAP_8, auto_assign_room_types=False, auto_check_doors=False),
        'toggle_doors': make_toggle_positions(_MAP_8, 5),
    },
    {
        'student_floor_map': FloorMap(_MAP_9, auto_assign_room_types=False, auto_check_doors=False),
        'sample_floor_map': SampleFloorMap(_MAP_9, auto_assign_room_types=False, auto_check_doors=False),
        'toggle_doors': make_toggle_positions(_MAP_9, 6),
    },
    {
        'student_floor_map': FloorMap(_MAP_10, auto_assign_room_types=False, auto_check_doors=False),
        'sample_floor_map': SampleFloorMap(_MAP_10, auto_assign_room_types=False, auto_check_doors=False),
        'toggle_doors': make_toggle_positions(_MAP_10, 7),
    },
]


if __name__ == "__main__":
    run_testcases_broadcasting(
        test,
        check_correctness,
        testcases,
        func_to_check=student_get_conductivity_mask,
        module_to_check=student_floor_map_module,
        task_name='Task 1.3 - Broadcasting Test: FloorMap.get_conductivity_mask',
        ignore_modified_args=['student_floor_map', 'sample_floor_map'],
    )
