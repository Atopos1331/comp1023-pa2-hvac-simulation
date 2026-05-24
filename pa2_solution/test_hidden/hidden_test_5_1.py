import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
from core import Scoring
from sample_modules.core import Scoring as SampleScoring
from test_support import run_testcases


def test(room_weights, is_student=True):
    ScoringClass = Scoring if is_student else SampleScoring
    return ScoringClass()._build_weight_lookup(room_weights)


def check_correctness(result_student, result_sample):
    return np.isclose(result_student, result_sample).all()


testcases = [
    {
        'room_weights': {'A': 99.0, 'D': 22.0, 'C': 35.0},
    },
    {
        'room_weights': {'X': 0.5, 'Y': 1.5, 'A': 2.4, 'C': 1.7},
    },
    {
        'room_weights': {'B': 8.0, 'M': 1.25, 'Q': 6.5},
    },
    {
        'room_weights': {'A': 3.3, 'L': 0.0, 'Z': 7.7},
    },
    {
        'room_weights': {'A': -1.0, 'B': 0.0, 'C': 2.5},
    },
    {
        'room_weights': {},
    },
    {
        'room_weights': {'Z': 5.5},
    },
    {
        'room_weights': {chr(ord('A') + i): float(i % 5 - 2) for i in range(26)},
    },
    {
        'room_weights': {'A': 0.1, 'M': 100.0, 'Q': 3.3, 'Z': -7.5},
    },
    {
        'room_weights': {chr(ord('A') + i): i / 10.0 for i in range(0, 26, 2)},
    },
]


if __name__ == "__main__":
    run_testcases(test, check_correctness, testcases, task_name='Hidden Task 5.1: Scoring._build_weight_lookup')
