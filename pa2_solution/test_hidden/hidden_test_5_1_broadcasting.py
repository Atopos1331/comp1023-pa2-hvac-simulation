import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import core.scoring as student_scoring_module
import numpy as np
from core.scoring import _build_weight_lookup as student_build_weight_lookup
from sample_modules.core import Scoring as SampleScoring
from test_support import run_testcases_broadcasting


def make_room_weights(scale, offset=0.0, keep_mod=None):
    weights = {}
    for i, letter in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        if keep_mod is not None and i % keep_mod == 0:
            continue
        weights[letter] = offset + scale * (i + 1)
    return weights


def test(room_weights, is_student=True):
    if is_student:
        return student_build_weight_lookup(room_weights)
    return SampleScoring()._build_weight_lookup(room_weights)


def check_correctness(result_student, result_sample):
    return np.isclose(result_student, result_sample).all()


testcases = [
    {
        'room_weights': {'A': 99.0, 'D': 22.0, 'C': 35.0},
    },
    {
        'room_weights': make_room_weights(scale=0.8, offset=1.0),
    },
    {
        'room_weights': make_room_weights(scale=1.7, offset=-4.0),
    },
    {
        'room_weights': make_room_weights(scale=2.2, keep_mod=3),
    },
    {
        'room_weights': make_room_weights(scale=0.3),
    },
    {
        'room_weights': make_room_weights(scale=0.6, offset=-1.0, keep_mod=2),
    },
    {
        'room_weights': make_room_weights(scale=1.1, offset=2.0, keep_mod=4),
    },
    {
        'room_weights': make_room_weights(scale=1.7, offset=-3.0, keep_mod=5),
    },
    {
        'room_weights': make_room_weights(scale=2.4, offset=0.5, keep_mod=6),
    },
    {
        'room_weights': make_room_weights(scale=0.25, offset=10.0, keep_mod=7),
    },
]


if __name__ == "__main__":
    run_testcases_broadcasting(
        test,
        check_correctness,
        testcases,
        func_to_check=student_build_weight_lookup,
        module_to_check=student_scoring_module,
        task_name='Hidden Task 5.1 - Broadcasting Test: Scoring._build_weight_lookup',
    )
