import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
from core import FloorMap
from sample_modules.core import FloorMap as SampleFloorMap
from test_support import run_testcases


def test(student_floor_map, sample_floor_map, start_row, start_col, toggle_doors=None, is_student=True):
    floor_map = student_floor_map if is_student else sample_floor_map
    floor_map.room_types = np.full((floor_map.height, floor_map.width), 'x', dtype=object)
    if toggle_doors:
        for row, col in toggle_doors:
            floor_map.toggle_door(row, col)
    cells, labels = ([], [])
    floor_map._flood_fill(start_row, start_col, cells, labels)
    return (sorted(cells), sorted(labels))


def check_correctness(result_student, result_sample):
    return result_student == result_sample


testcases = [
    {
        'student_floor_map': FloorMap(
            "@C@*#\n" "#A..#\n" "@**@@\n" "#...#\n" "#@*@#\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "@C@*#\n" "#A..#\n" "@**@@\n" "#...#\n" "#@*@#\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 1,
        'start_col': 1,
    },
    {
        'student_floor_map': FloorMap(
            "@C@*#\n" "#A..#\n" "@**@@\n" "#...#\n" "#@*@#\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "@C@*#\n" "#A..#\n" "@**@@\n" "#...#\n" "#@*@#\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 1,
        'start_col': 1,
        'toggle_doors': [(0, 3), (2, 1), (2, 2), (4, 2)],
    },
    {
        'student_floor_map': FloorMap(
            "A.#.@.B#\n" "C@.@@..@\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A.#.@.B#\n" "C@.@@..@\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 0,
        'start_col': 0,
    },
    {
        'student_floor_map': FloorMap(
            "A.#.@.B#\n" "C@.@@..@\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A.#.@.B#\n" "C@.@@..@\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 1,
        'start_col': 6,
    },
    {
        'student_floor_map': FloorMap(
            "A.#.@.B#\n" "C@.@@..@\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A.#.@.B#\n" "C@.@@..@\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 1,
        'start_col': 2,
    },
    {
        'student_floor_map': FloorMap(
            "A..#\n" ".#.#\n" "B..A\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A..#\n" ".#.#\n" "B..A\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 2,
        'start_col': 0,
    },
    {
        'student_floor_map': FloorMap(
            "#####\n" "#A..#\n" "#.#.#\n" "#..A#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#####\n" "#A..#\n" "#.#.#\n" "#..A#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 1,
        'start_col': 3,
    },
    {
        'student_floor_map': FloorMap(
            "#####\n" "#A..#\n" "#.#.#\n" "#..A#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#####\n" "#A..#\n" "#.#.#\n" "#..A#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 0,
        'start_col': 0,
    },
    {
        'student_floor_map': FloorMap(
            "##*##\n" "#A.B#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "##*##\n" "#A.B#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 0,
        'start_col': 2,
    },
    {
        'student_floor_map': FloorMap(
            "#######\n" "#A...##\n" "###.###\n" "##...B#\n" "#######\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#######\n" "#A...##\n" "###.###\n" "##...B#\n" "#######\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'start_row': 1,
        'start_col': 1,
    },
]


if __name__ == "__main__":
    run_testcases(
        test,
        check_correctness,
        testcases,
        task_name='Hidden Task 1.2.1: FloorMap._flood_fill',
        ignore_modified_args=['student_floor_map', 'sample_floor_map'],
    )
