import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
from core import FloorMap
from encrypted_solution.core import FloorMap as SampleFloorMap
from test_support import run_testcases


def test(student_floor_map, sample_floor_map, is_student=True):
    floor_map = student_floor_map if is_student else sample_floor_map
    floor_map._assign_room_types()
    return floor_map.room_types


def check_correctness(result_student, result_sample):
    return np.array_equal(result_student, result_sample)


testcases = [
    {
        'student_floor_map': FloorMap(
            "...\n" "#A#\n" "###\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "...\n" "#A#\n" "###\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "#####\n" "#A@.#\n" "#.@.#\n" "#.@B#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#####\n" "#A@.#\n" "#.@.#\n" "#.@B#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "..#.A\n" "..@..\n" "..#.B\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "..#.A\n" "..@..\n" "..#.B\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "#####\n" "#A..#\n" "#####\n" "#..B#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#####\n" "#A..#\n" "#####\n" "#..B#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "A#..\n" ".#..\n" "..#B\n" "..#.\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A#..\n" ".#..\n" "..#B\n" "..#.\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
]


if __name__ == "__main__":
    run_testcases(
        test,
        check_correctness,
        testcases,
        task_name='Task 1.2.2: FloorMap._assign_room_types',
        ignore_modified_args=['student_floor_map', 'sample_floor_map'],
    )
