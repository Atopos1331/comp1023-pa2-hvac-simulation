import os.path
import sys

# to import from parent directory
_current_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(_current_dir))

import numpy as np
from core import Simulator
from sample_modules.core import ACUnit, Simulator as SampleSimulator
from test_support import run_testcases


def test(temp_field, ac_units, is_student=True):
    SimulatorClass = Simulator if is_student else SampleSimulator
    simulator = SimulatorClass()
    return simulator._ac_injection(temp_field, ac_units)


def check_correctness(result_student, result_sample):
    temp_s, energy_s = result_student
    temp_r, energy_r = result_sample
    return (
        np.isclose(temp_s, temp_r).all()
        and energy_s.keys() == energy_r.keys()
        and all(np.isclose(energy_s[k], energy_r[k]) for k in energy_s)
    )


testcases = [
    {
        'temp_field': np.array([[0.0, 10.0], [1.0, 9.0], [2.0, 8.0], [3.0, 7.0], [4.0, 6.0]]),
        'ac_units': [
            ACUnit('AC1', row=1, col=0, power_level=5, mode=ACUnit.MODE_COOL),
            ACUnit('AC2', row=2, col=1, power_level=3, mode=ACUnit.MODE_HEAT),
            ACUnit('AC3', row=0, col=1, power_level=4, mode=ACUnit.MODE_OFF),
            ACUnit('AC4', row=4, col=0, power_level=0, mode=ACUnit.MODE_COOL),
        ],
    },
    {
        'temp_field': np.linspace(-5.0, 19.0, num=25).reshape((5, 5)),
        'ac_units': [
            ACUnit('AC1', row=1, col=4, power_level=2, mode=ACUnit.MODE_COOL),
            ACUnit('AC2', row=3, col=3, power_level=2, mode=ACUnit.MODE_HEAT),
        ],
    },
    {
        'temp_field': np.full((4, 4), 21.0),
        'ac_units': [
            ACUnit('AC1', row=0, col=0, power_level=1, mode=ACUnit.MODE_HEAT),
            ACUnit('AC2', row=3, col=3, power_level=5, mode=ACUnit.MODE_COOL),
            ACUnit('AC3', row=1, col=2, power_level=2, mode=ACUnit.MODE_HEAT),
        ],
    },
    {
        'temp_field': np.arange(18.0, 54.0).reshape((6, 6)),
        'ac_units': [
            ACUnit('AC1', row=2, col=2, power_level=3, mode=ACUnit.MODE_COOL),
            ACUnit('AC2', row=2, col=2, power_level=1, mode=ACUnit.MODE_HEAT),
            ACUnit('AC3', row=5, col=0, power_level=4, mode=ACUnit.MODE_OFF),
        ],
    },
    {
        'temp_field': np.full((3, 3), 20.0),
        'ac_units': [],
    },
    {
        'temp_field': np.linspace(10.0, 18.0, num=9).reshape((3, 3)),
        'ac_units': [
            ACUnit('dup', row=1, col=1, power_level=2, mode=ACUnit.MODE_HEAT),
            ACUnit('dup', row=0, col=2, power_level=5, mode=ACUnit.MODE_COOL),
        ],
    },
    {
        'temp_field': np.array([[18.0, 19.0, 20.0, 21.0, 22.0, 23.0]]),
        'ac_units': [
            ACUnit('row_cool', row=0, col=1, power_level=1, mode=ACUnit.MODE_COOL),
            ACUnit('row_heat', row=0, col=4, power_level=4, mode=ACUnit.MODE_HEAT),
            ACUnit('row_off', row=0, col=5, power_level=3, mode=ACUnit.MODE_OFF),
        ],
    },
    {
        'temp_field': np.array([[12.0], [14.0], [16.0], [18.0], [20.0], [22.0]]),
        'ac_units': [ACUnit('col_heat', row=2, col=0, power_level=5, mode=ACUnit.MODE_HEAT)],
    },
    {
        'temp_field': np.arange(5.0, 25.0).reshape((4, 5)),
        'ac_units': [
            ACUnit('mix1', row=0, col=4, power_level=2, mode=ACUnit.MODE_COOL),
            ACUnit('mix2', row=3, col=0, power_level=5, mode=ACUnit.MODE_HEAT),
            ACUnit('mix3', row=2, col=2, power_level=0, mode=ACUnit.MODE_COOL),
        ],
    },
    {
        'temp_field': np.full((2, 3), 23.5),
        'ac_units': [
            ACUnit('overlap1', row=1, col=1, power_level=1, mode=ACUnit.MODE_HEAT),
            ACUnit('overlap2', row=1, col=1, power_level=4, mode=ACUnit.MODE_COOL),
            ACUnit('edge', row=0, col=2, power_level=2, mode=ACUnit.MODE_HEAT),
        ],
    },
]


if __name__ == "__main__":
    run_testcases(test, check_correctness, testcases, task_name='Hidden Task 4.1: Simulator._ac_injection')
