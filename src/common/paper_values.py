"""Externally reported reference values, transcribed once.

This module is the single place where externally reported reference values
enter the code base. Table builders read the ``Paper-reported`` column from
here and the ``Reproduced`` column from result CSV files, so the two can never
be mixed up by a copy-paste slip.

All values below are ``[Paper-reported]``. None of them was produced by this
repository. Values read off a figure (rather than a table) are approximate and
are marked as such.

"""

from __future__ import annotations

from typing import Final

# Reported table values.
PAPER_TABLE1: Final[dict[str, dict[str, float]]] = {
    "FCFS": {
        "avg_completion_time_ms": 350.0,
        "throughput_tasks_per_s": 2.8,
        "avg_response_time_ms": 200.0,
    },
    "SJF": {
        "avg_completion_time_ms": 290.0,
        "throughput_tasks_per_s": 3.1,
        "avg_response_time_ms": 170.0,
    },
    "RR": {
        "avg_completion_time_ms": 310.0,
        "throughput_tasks_per_s": 3.0,
        "avg_response_time_ms": 180.0,
    },
    "DDQN": {
        "avg_completion_time_ms": 250.0,
        "throughput_tasks_per_s": 3.5,
        "avg_response_time_ms": 150.0,
    },
}

# Approximate values read from the load-level charts.
PAPER_FIGURE2_APPROX: Final[dict[str, dict[str, float]]] = {
    "light": {"completion_time_ms": 250.0, "cpu_utilisation_pct": 85.0, "response_time_ms": 150.0},
    "medium": {"completion_time_ms": 300.0, "cpu_utilisation_pct": 90.0, "response_time_ms": 180.0},
    "heavy": {"completion_time_ms": 350.0, "cpu_utilisation_pct": 92.0, "response_time_ms": 210.0},
}

# Epoch count reported for training.
PAPER_TRAINING_EPOCHS: Final = 2000
