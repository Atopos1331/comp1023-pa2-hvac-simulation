import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
from core import FloorMap
from encrypted_solution.core import FloorMap as SampleFloorMap
from test_support import run_testcases


def test(student_floor_map, sample_floor_map, toggle_doors=None, is_student=True):
    m = student_floor_map if is_student else sample_floor_map
    if toggle_doors:
        for row, col in toggle_doors:
            m.toggle_door(row, col)
    return m.get_conductivity_mask()


def check_correctness(result_student, result_sample):
    return np.isclose(result_student, result_sample).all()


testcases = [
    {
        'student_floor_map': FloorMap(
            "##*##\n" "#...#\n" "#.A.#\n" "#...#\n" "@@@@@\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "##*##\n" "#...#\n" "#.A.#\n" "#...#\n" "@@@@@\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "##*##\n" "#...#\n" "#.A.#\n" "#..B#\n" "#@*@#\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "##*##\n" "#...#\n" "#.A.#\n" "#..B#\n" "#@*@#\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'toggle_doors': [(0, 2), (4, 2)],
    },
    {
        'student_floor_map': FloorMap(
            "A...\n" "....\n" "...B\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A...\n" "....\n" "...B\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "##*##\n" "#A..#\n" "#...#\n" "#..B#\n" "#####\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "##*##\n" "#A..#\n" "#...#\n" "#..B#\n" "#####\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'toggle_doors': [(0, 2)],
    },
    {
        'student_floor_map': FloorMap(
            "@@@\n" "@A@\n" "@@@\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "@@@\n" "@A@\n" "@@@\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
    },
]


if __name__ == "__main__":
    run_testcases(
        test,
        check_correctness,
        testcases,
        task_name='Task 1.3: FloorMap.get_conductivity_mask',
        ignore_modified_args=['student_floor_map', 'sample_floor_map'],
    )
