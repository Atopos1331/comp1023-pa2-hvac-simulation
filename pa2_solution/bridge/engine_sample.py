"""GUI-facing Engine wired to `sample_modules.core`."""

import sample_modules.core as core_module

from .engine_base import BaseEngine


class Engine(BaseEngine):
    CORE = core_module
