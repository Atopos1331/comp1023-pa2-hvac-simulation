import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import core.scoring as student_scoring_module
import numpy as np
from core import Scoring
from core.scoring import get_room_type_weight_mask as student_get_room_type_weight_mask
from sample_modules.core import FloorMap, Scoring as SampleScoring
from test_support import run_testcases_broadcasting


def make_large_map(rows, cols, row_period, col_period):
    lines = []
    for r in range(rows):
        chars = []
        for c in range(cols):
            if r % row_period == row_period - 1 or c % col_period == col_period - 1:
                chars.append('#')
            else:
                block_id = r // row_period * 11 + c // col_period
                chars.append(chr(ord('A') + block_id % 26))
        lines.append(''.join(chars))
    return '\n'.join(lines) + '\n'


def make_room_weights(scale, offset=0.0):
    return {chr(ord('A') + i): offset + scale * (i + 1) for i in range(26)}


def test(floor_map, room_weights, is_student=True):
    ScoringClass = Scoring if is_student else SampleScoring
    return ScoringClass().get_room_type_weight_mask(floor_map, room_weights)


def check_correctness(result_student, result_sample):
    return np.isclose(result_student, result_sample).all()


testcases = [
    {
        'floor_map': FloorMap(make_large_map(48, 64, 5, 6)),
        'room_weights': make_room_weights(scale=0.75),
    },
    {
        'floor_map': FloorMap(make_large_map(180, 140, 7, 8)),
        'room_weights': make_room_weights(scale=1.1, offset=-1.5),
    },
    {
        'floor_map': FloorMap(make_large_map(300, 220, 9, 10)),
        'room_weights': make_room_weights(scale=1.4),
    },
    {
        'floor_map': FloorMap(make_large_map(32, 48, 4, 5)),
        'room_weights': make_room_weights(scale=0.55, offset=0.5),
    },
    {
        'floor_map': FloorMap(make_large_map(64, 72, 5, 6)),
        'room_weights': make_room_weights(scale=0.85),
    },
    {
        'floor_map': FloorMap(make_large_map(96, 128, 6, 7)),
        'room_weights': make_room_weights(scale=1.0, offset=-0.25),
    },
    {
        'floor_map': FloorMap(make_large_map(128, 160, 7, 8)),
        'room_weights': make_room_weights(scale=1.15),
    },
    {
        'floor_map': FloorMap(make_large_map(160, 192, 8, 9)),
        'room_weights': make_room_weights(scale=1.3, offset=0.75),
    },
    {
        'floor_map': FloorMap(make_large_map(220, 240, 9, 10)),
        'room_weights': make_room_weights(scale=1.45, offset=-1.0),
    },
    {
        'floor_map': FloorMap(make_large_map(280, 300, 10, 11)),
        'room_weights': make_room_weights(scale=1.6, offset=1.5),
    },
]


if __name__ == "__main__":
    run_testcases_broadcasting(
        test,
        check_correctness,
        testcases,
        func_to_check=student_get_room_type_weight_mask,
        module_to_check=student_scoring_module,
        task_name='Hidden Task 5.2 - Broadcasting Test: Scoring.get_room_type_weight_mask',
    )
