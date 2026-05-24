import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
from core import FloorMap
from sample_modules.core import FloorMap as SampleFloorMap
from test_support import run_testcases


def test(student_floor_map, sample_floor_map, toggle_doors=None, is_student=True):
    floor_map = student_floor_map if is_student else sample_floor_map
    if toggle_doors:
        for row, col in toggle_doors:
            floor_map.toggle_door(row, col)
    return floor_map.get_conductivity_mask()


def check_correctness(result_student, result_sample):
    return np.isclose(result_student, result_sample).all()


testcases = [
    {
        'student_floor_map': FloorMap(
            "@C@*#\n" "#A.B#\n" "@**@@\n" "#...#\n" "#@*@#\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "@C@*#\n" "#A.B#\n" "@**@@\n" "#...#\n" "#@*@#\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "@C@*#\n" "#A.B#\n" "@**@@\n" "#...#\n" "#@*@#\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "@C@*#\n" "#A.B#\n" "@**@@\n" "#...#\n" "#@*@#\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'toggle_doors': [(0, 3), (2, 1)],
    },
    {
        'student_floor_map': FloorMap(
            "A@#*#@B\n" "C#DEF#G\n" "H*IJK*L\n" "M#NOP#Q\n" "R@#*#@S\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A@#*#@B\n" "C#DEF#G\n" "H*IJK*L\n" "M#NOP#Q\n" "R@#*#@S\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'toggle_doors': [(0, 3)],
    },
    {
        'student_floor_map': FloorMap(
            "##*##\n" "#A.B#\n" "#...#\n" "#C.D#\n" "##*##\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "##*##\n" "#A.B#\n" "#...#\n" "#C.D#\n" "##*##\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'toggle_doors': [(0, 2), (4, 2)],
    },
    {
        'student_floor_map': FloorMap(
            "#####\n" "#A..#\n" "#.#B#\n" "#..C#\n" "#####\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#####\n" "#A..#\n" "#.#B#\n" "#..C#\n" "#####\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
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
            "##*##\n" "#A..#\n" "#...#\n" "#..B#\n" "##*##\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "##*##\n" "#A..#\n" "#...#\n" "#..B#\n" "##*##\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "#####\n" "#A*B#\n" "#####\n" "#C*D#\n" "#####\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#####\n" "#A*B#\n" "#####\n" "#C*D#\n" "#####\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'toggle_doors': [(1, 2)],
    },
    {
        'student_floor_map': FloorMap(
            "@@@@@\n" "@A.A@\n" "@*@*@\n" "@B.B@\n" "@@@@@\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "@@@@@\n" "@A.A@\n" "@*@*@\n" "@B.B@\n" "@@@@@\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'toggle_doors': [(2, 1), (2, 3)],
    },
    {
        'student_floor_map': FloorMap(
            "A..#..B\n" "...*...\n" "...#...\n" "C..#..D\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A..#..B\n" "...*...\n" "...#...\n" "C..#..D\n",
            auto_assign_room_types=False,
            auto_check_doors=False,
        ),
        'toggle_doors': [(1, 3)],
    },
]


if __name__ == "__main__":
    run_testcases(
        test,
        check_correctness,
        testcases,
        task_name='Hidden Task 1.3: FloorMap.get_conductivity_mask',
        ignore_modified_args=['student_floor_map', 'sample_floor_map'],
    )
