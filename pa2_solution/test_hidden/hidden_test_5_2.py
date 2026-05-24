import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
from core import Scoring
from sample_modules.core import FloorMap, Scoring as SampleScoring
from test_support import run_testcases


def test(floor_map, room_weights, is_student=True):
    ScoringClass = Scoring if is_student else SampleScoring
    return ScoringClass().get_room_type_weight_mask(floor_map, room_weights)


def check_correctness(result_student, result_sample):
    return np.isclose(result_student, result_sample).all()


testcases = [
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
    },
    {
        'floor_map': FloorMap("A.#.@.B#\n" "C@.@@..@\n"),
        'room_weights': {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'E': 0.5, 'F': 0.2},
    },
    {
        'floor_map': FloorMap("#####\n" "#A..#\n" "#.#.#\n" "#..B#\n" "#####\n"),
        'room_weights': {'A': 2.0, 'B': 5.0, 'C': 1.0},
    },
    {
        'floor_map': FloorMap("A..#B\n" "..@..\n" "C..#D\n"),
        'room_weights': {'A': 1.0, 'B': 4.0, 'C': 2.0, 'D': 3.0},
    },
    {
        'floor_map': FloorMap("A...\n" "....\n" "...B\n"),
        'room_weights': {'A': 2.0},
    },
    {
        'floor_map': FloorMap("#####\n" "#A#B#\n" "#.#.#\n" "#C#D#\n" "#####\n"),
        'room_weights': {'A': 1.0, 'B': 2.0, 'C': 3.0, 'D': 4.0},
    },
    {
        'floor_map': FloorMap("A..#..B\n" "...#...\n" "C..#..D\n"),
        'room_weights': {'A': 1.0, 'B': 4.0, 'C': 2.0},
    },
    {
        'floor_map': FloorMap("@@@@@\n" "@A.B@\n" "@.@.@\n" "@C.D@\n" "@@@@@\n"),
        'room_weights': {'A': 5.0, 'B': 4.0, 'C': 3.0, 'D': 2.0},
    },
    {
        'floor_map': FloorMap("#####\n" "#A.B#\n" "#...#\n" "#C.D#\n" "#####\n"),
        'room_weights': {'A': 2.5, 'C': 7.5, 'D': 1.25},
    },
    {
        'floor_map': FloorMap("..#..\n" "A.#.B\n" "..#..\n" "C.#.D\n" "..#..\n"),
        'room_weights': {'A': 0.5, 'B': 1.5, 'C': 2.5, 'D': 3.5},
    },
]


if __name__ == "__main__":
    run_testcases(test, check_correctness, testcases, task_name='Hidden Task 5.2: Scoring.get_room_type_weight_mask')
