import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
import core.scoring as student_scoring_module
from core import Scoring
from sample_modules.core import FloorMap, Scoring as SampleScoring
from test_support import run_testcases_broadcasting


student_compute_comfort_score = student_scoring_module.compute_comfort_score


def make_large_map(rows, cols, row_period, col_period):
    lines = []
    for r in range(rows):
        chars = []
        for c in range(cols):
            if r % row_period == row_period - 1 or c % col_period == col_period - 1:
                chars.append('#')
            else:
                block_id = r // row_period * 13 + c // col_period
                chars.append(chr(ord('A') + block_id % 26))
        lines.append(''.join(chars))
    return '\n'.join(lines) + '\n'


def make_room_weights(scale, offset=0.0):
    return {chr(ord('A') + i): offset + scale * (i + 1) for i in range(26)}


def make_temperature_field(rows, cols, row_scale, col_scale, offset=0.0):
    return np.fromfunction(lambda r, c: offset + row_scale * r + col_scale * c, (rows, cols), dtype=float)


def test(floor_map, room_weights, setpoint_temp, temperature_field, is_student=True):
    ScoringClass = Scoring if is_student else SampleScoring
    return ScoringClass().compute_comfort_score(floor_map, room_weights, setpoint_temp, temperature_field)


def check_correctness(result_student, result_sample):
    return np.isclose(result_student, result_sample)


testcases = [
    {
        'floor_map': FloorMap(make_large_map(64, 80, 5, 6)),
        'room_weights': make_room_weights(scale=0.5),
        'setpoint_temp': 23.0,
        'temperature_field': make_temperature_field(64, 80, 0.04, 0.02, offset=17.0),
    },
    {
        'floor_map': FloorMap(make_large_map(180, 160, 7, 8)),
        'room_weights': make_room_weights(scale=0.9, offset=-2.0),
        'setpoint_temp': 24.5,
        'temperature_field': make_temperature_field(180, 160, 0.015, 0.01, offset=18.5),
    },
    {
        'floor_map': FloorMap(make_large_map(320, 240, 9, 10)),
        'room_weights': make_room_weights(scale=1.2, offset=0.25),
        'setpoint_temp': 26.0,
        'temperature_field': make_temperature_field(320, 240, 0.008, 0.012, offset=16.0),
    },
    {
        'floor_map': FloorMap(make_large_map(48, 64, 4, 5)),
        'room_weights': make_room_weights(scale=0.35, offset=1.0),
        'setpoint_temp': 22.0,
        'temperature_field': make_temperature_field(48, 64, 0.03, 0.025, offset=18.0),
    },
    {
        'floor_map': FloorMap(make_large_map(80, 96, 5, 6)),
        'room_weights': make_room_weights(scale=0.55, offset=0.5),
        'setpoint_temp': 23.5,
        'temperature_field': make_temperature_field(80, 96, 0.025, 0.018, offset=17.5),
    },
    {
        'floor_map': FloorMap(make_large_map(112, 144, 6, 7)),
        'room_weights': make_room_weights(scale=0.7, offset=0.25),
        'setpoint_temp': 24.0,
        'temperature_field': make_temperature_field(112, 144, 0.02, 0.014, offset=18.0),
    },
    {
        'floor_map': FloorMap(make_large_map(160, 192, 7, 8)),
        'room_weights': make_room_weights(scale=0.85, offset=0.75),
        'setpoint_temp': 24.5,
        'temperature_field': make_temperature_field(160, 192, 0.014, 0.012, offset=18.5),
    },
    {
        'floor_map': FloorMap(make_large_map(208, 224, 8, 9)),
        'room_weights': make_room_weights(scale=1.0, offset=1.0),
        'setpoint_temp': 25.0,
        'temperature_field': make_temperature_field(208, 224, 0.012, 0.011, offset=17.0),
    },
    {
        'floor_map': FloorMap(make_large_map(256, 288, 9, 10)),
        'room_weights': make_room_weights(scale=1.1, offset=0.5),
        'setpoint_temp': 25.5,
        'temperature_field': make_temperature_field(256, 288, 0.01, 0.009, offset=16.5),
    },
    {
        'floor_map': FloorMap(make_large_map(300, 320, 10, 11)),
        'room_weights': make_room_weights(scale=1.3, offset=0.75),
        'setpoint_temp': 26.5,
        'temperature_field': make_temperature_field(300, 320, 0.008, 0.01, offset=16.0),
    },
]


if __name__ == "__main__":
    run_testcases_broadcasting(
        test,
        check_correctness,
        testcases,
        func_to_check=student_compute_comfort_score,
        module_to_check=student_scoring_module,
        task_name='Hidden Task 5.3 - Broadcasting Test: compute_comfort_score(...)',
    )
