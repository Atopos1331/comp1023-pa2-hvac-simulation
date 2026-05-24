import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

from core import FloorMap
from sample_modules.core import FloorMap as SampleFloorMap
from test_support import run_testcases


def test(student_floor_map, sample_floor_map, is_student=True):
    floor_map = student_floor_map if is_student else sample_floor_map
    return floor_map.check_doors()


def check_correctness(result_student, result_sample):
    return result_student == result_sample


testcases = [
    {
        'student_floor_map': FloorMap(
            ".@.\n" ".*.\n" "A#.\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            ".@.\n" ".*.\n" "A#.\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "*****\n" "*ABC*\n" "*DEF*\n" "*GHI*\n" "*****\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "*****\n" "*ABC*\n" "*DEF*\n" "*GHI*\n" "*****\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "#*@@#\n" "#.@C#\n" "#.*.#\n" "#.@.@\n" "@*@*@\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#*@@#\n" "#.@C#\n" "#.*.#\n" "#.@.@\n" "@*@*@\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "A#.\n" ".*#\n" ".#.\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A#.\n" ".*#\n" ".#.\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "@@@@@\n" "#.@C#\n" "#.*.#\n" "#.*.#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "@@@@@\n" "#.@C#\n" "#.*.#\n" "#.*.#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "###*###\n" "#A...B#\n" "###.###\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "###*###\n" "#A...B#\n" "###.###\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "#*#\n" "A*A\n" "#*#\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#*#\n" "A*A\n" "#*#\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "A..\n" "...\n" "..B\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "A..\n" "...\n" "..B\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "#####\n" "#A*B#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#####\n" "#A*B#\n" "#####\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
    {
        'student_floor_map': FloorMap(
            "#######\n" "#A#*#B#\n" "#..*..#\n" "#C#*#D#\n" "#######\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
        'sample_floor_map': SampleFloorMap(
            "#######\n" "#A#*#B#\n" "#..*..#\n" "#C#*#D#\n" "#######\n",
            auto_check_doors=False,
            auto_assign_room_types=False,
        ),
    },
]


if __name__ == "__main__":
    run_testcases(test, check_correctness, testcases, task_name='Hidden Task 1.1: FloorMap.check_doors')
