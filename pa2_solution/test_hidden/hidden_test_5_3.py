import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
from core import Scoring
from sample_modules.core import FloorMap, Scoring as SampleScoring
from test_support import run_testcases


def test(floor_map, room_weights, setpoint_temp, temperature_field, is_student=True):
    ScoringClass = Scoring if is_student else SampleScoring
    return ScoringClass().compute_comfort_score(floor_map, room_weights, setpoint_temp, temperature_field)


def check_correctness(result_student, result_sample):
    return np.isclose(result_student, result_sample)


testcases = [
    {
        'floor_map': FloorMap("AAA###\n" "######\n" "BBB###\n"),
        'room_weights': {'A': 1.0, 'B': 2.0, 'C': 3.0},
        'setpoint_temp': 22.0,
        'temperature_field': np.array(
            [
                [
                    20.0,
                    24.0,
                    22.0,
                    30.0,
                    30.0,
                    30.0,
                ],
                [
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                ],
                [
                    21.0,
                    25.0,
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                ],
            ],
            dtype=float,
        ),
    },
    {
        'floor_map': FloorMap("A@#*#@B\n" "C#DEF#G\n" "H*IJK*L\n" "M#NOP#Q\n" "R@#*#@S\n"),
        'room_weights': {
            'A': 1.0,
            'B': 2.0,
            'C': 3.0,
            'D': 4.0,
            'E': 5.0,
            'F': 6.0,
            'G': 7.0,
            'H': 8.0,
            'I': 9.0,
            'J': 10.0,
            'K': 11.0,
            'L': 12.0,
            'M': 13.0,
            'N': 14.0,
            'O': 15.0,
            'P': 16.0,
            'Q': 17.0,
            'R': 18.0,
            'S': 19.0,
        },
        'setpoint_temp': 20.0,
        'temperature_field': np.array(
            [
                [
                    18.0,
                    17.0,
                    16.0,
                    15.0,
                    14.0,
                    13.0,
                    12.0,
                ],
                [
                    19.0,
                    25.0,
                    22.0,
                    21.0,
                    20.0,
                    23.0,
                    24.0,
                ],
                [
                    26.0,
                    18.0,
                    17.0,
                    16.0,
                    15.0,
                    19.0,
                    20.0,
                ],
                [
                    21.0,
                    24.0,
                    20.0,
                    19.0,
                    18.0,
                    17.0,
                    16.0,
                ],
                [
                    30.0,
                    29.0,
                    28.0,
                    27.0,
                    26.0,
                    25.0,
                    24.0,
                ],
            ],
            dtype=float,
        ),
    },
    {
        'floor_map': FloorMap("A..#B\n" "..@..\n" "C..#D\n"),
        'room_weights': {'A': 1.0, 'B': 4.0, 'C': 2.0, 'D': 3.0},
        'setpoint_temp': 24.5,
        'temperature_field': np.array(
            [
                [
                    22.0,
                    23.0,
                    24.0,
                    30.0,
                    28.0,
                ],
                [
                    23.0,
                    24.0,
                    30.0,
                    25.0,
                    26.0,
                ],
                [
                    21.0,
                    22.0,
                    23.0,
                    30.0,
                    27.0,
                ],
            ],
            dtype=float,
        ),
    },
    {
        'floor_map': FloorMap("A...\n" "....\n" "...B\n"),
        'room_weights': {'A': 2.0},
        'setpoint_temp': 19.0,
        'temperature_field': np.array(
            [
                [
                    19.0,
                    18.0,
                    17.0,
                    16.0,
                ],
                [
                    20.0,
                    21.0,
                    22.0,
                    23.0,
                ],
                [
                    24.0,
                    25.0,
                    26.0,
                    27.0,
                ],
            ],
            dtype=float,
        ),
    },
    {
        'floor_map': FloorMap("#####\n" "#A..#\n" "#.#B#\n" "#..C#\n" "#####\n"),
        'room_weights': {'A': 1.0, 'B': 2.0, 'C': 3.0},
        'setpoint_temp': 23.0,
        'temperature_field': np.array(
            [
                [
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                ],
                [
                    30.0,
                    22.0,
                    21.0,
                    20.0,
                    30.0,
                ],
                [
                    30.0,
                    23.0,
                    30.0,
                    25.0,
                    30.0,
                ],
                [
                    30.0,
                    24.0,
                    26.0,
                    27.0,
                    30.0,
                ],
                [
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                ],
            ],
            dtype=float,
        ),
    },
    {
        'floor_map': FloorMap("A..#..B\n" "...#...\n" "C..#..D\n"),
        'room_weights': {'A': 1.0, 'B': 4.0, 'C': 2.0, 'D': 3.0},
        'setpoint_temp': 24.0,
        'temperature_field': np.array(
            [
                [
                    22.0,
                    23.0,
                    24.0,
                    30.0,
                    26.0,
                    27.0,
                    28.0,
                ],
                [
                    23.0,
                    24.0,
                    25.0,
                    30.0,
                    24.0,
                    25.0,
                    26.0,
                ],
                [
                    20.0,
                    21.0,
                    22.0,
                    30.0,
                    23.0,
                    24.0,
                    25.0,
                ],
            ],
            dtype=float,
        ),
    },
    {
        'floor_map': FloorMap("AA..\n" "..BB\n" "CC..\n"),
        'room_weights': {'A': 2.0, 'B': 1.0, 'C': 3.0},
        'setpoint_temp': 21.5,
        'temperature_field': np.array(
            [
                [
                    21.0,
                    22.0,
                    23.0,
                    24.0,
                ],
                [
                    20.0,
                    21.0,
                    22.0,
                    23.0,
                ],
                [
                    19.0,
                    20.0,
                    21.0,
                    22.0,
                ],
            ],
            dtype=float,
        ),
    },
    {
        'floor_map': FloorMap("#####\n" "#A#.#\n" "#.#.#\n" "#.#B#\n" "#####\n"),
        'room_weights': {'A': 1.5, 'B': 2.5},
        'setpoint_temp': 19.0,
        'temperature_field': np.array(
            [
                [
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                ],
                [
                    30.0,
                    18.0,
                    30.0,
                    17.0,
                    30.0,
                ],
                [
                    30.0,
                    19.0,
                    30.0,
                    20.0,
                    30.0,
                ],
                [
                    30.0,
                    21.0,
                    30.0,
                    22.0,
                    30.0,
                ],
                [
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                ],
            ],
            dtype=float,
        ),
    },
    {
        'floor_map': FloorMap("A#B#C\n" "#####\n" "D#E#F\n"),
        'room_weights': {'A': 1.0, 'B': 1.5, 'C': 2.0, 'D': 2.5, 'E': 3.0, 'F': 3.5},
        'setpoint_temp': 20.0,
        'temperature_field': np.array(
            [
                [
                    20.0,
                    30.0,
                    21.0,
                    30.0,
                    22.0,
                ],
                [
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                ],
                [
                    19.0,
                    30.0,
                    18.0,
                    30.0,
                    17.0,
                ],
            ],
            dtype=float,
        ),
    },
    {
        'floor_map': FloorMap("#####\n" "#A.B#\n" "#...#\n" "#C.D#\n" "#####\n"),
        'room_weights': {'A': 2.0, 'B': 1.0, 'C': 3.0, 'D': 4.0},
        'setpoint_temp': 25.0,
        'temperature_field': np.array(
            [
                [
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                ],
                [
                    30.0,
                    24.0,
                    25.0,
                    26.0,
                    30.0,
                ],
                [
                    30.0,
                    23.0,
                    24.0,
                    25.0,
                    30.0,
                ],
                [
                    30.0,
                    22.0,
                    23.0,
                    24.0,
                    30.0,
                ],
                [
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                    30.0,
                ],
            ],
            dtype=float,
        ),
    },
]


if __name__ == "__main__":
    run_testcases(test, check_correctness, testcases, task_name='Hidden Task 5.3: compute_comfort_score(...)')
