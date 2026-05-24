import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
from core import FloorMap
from encrypted_solution.core import FloorMap as SampleFloorMap
from test_support import run_testcases


def test(student_floor_map, sample_floor_map, start_row, start_col, is_student=True):
    m = student_floor_map if is_student else sample_floor_map
    m.room_types = np.full((m.height, m.width), 'x', dtype=object)
    cells, labels = ([], [])
    m._flood_fill(start_row, start_col, cells, labels)
    return (sorted(cells), sorted(labels))


def check_correctness(result_student, result_sample):
    return result_student == result_sample


testcases = [
    {
        'student_floor_map': FloorMap(
            "#####\n" "#...#\n" "#.A.#\n" "#...#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#####\n" "#...#\n" "#.A.#\n" "#...#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 1,
        'start_col': 1,
    },
    {
        'student_floor_map': FloorMap(
            "#@@@#\n" "#..C#\n" "#.A.#\n" "#.#B#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#@@@#\n" "#..C#\n" "#.A.#\n" "#.#B#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 1,
        'start_col': 1,
    },
    {
        'student_floor_map': FloorMap(
            "A..\n" "...\n" "...\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A..\n" "...\n" "...\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 0,
        'start_col': 0,
    },
    {
        'student_floor_map': FloorMap(
            "A..#\n" ".#.#\n" "...B\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A..#\n" ".#.#\n" "...B\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 2,
        'start_col': 0,
    },
    {
        'student_floor_map': FloorMap(
            "#####\n" "#A.B#\n" "#...#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#####\n" "#A.B#\n" "#...#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 1,
        'start_col': 3,
    },
]


if __name__ == "__main__":
    run_testcases(test, check_correctness, testcases, task_name='Task 1.2.1: FloorMap._flood_fill')
