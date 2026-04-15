"""CSV/JSON logging and step-response metric computation."""

from __future__ import annotations

import csv
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List

import numpy as np

try:
    import matplotlib.pyplot as plt
except Exception:  # pragma: no cover
    plt = None


@dataclass
class StepResponseMetrics:
    recovery_time_s: float | None
    overshoot_percent: float
    steady_state_error_rad: float
    steady_state_error_deg: float


class SimulationLogger:
    def __init__(self) -> None:
        self.rows: List[Dict[str, float]] = []

