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

    def log(
        self,
        t: float,
        x: float,
        x_dot: float,
        theta: float,
        theta_dot: float,
        disturbance: float,
        pid_terms: Dict[str, float],
    ) -> None:
        self.rows.append(
            {
                "time_s": float(t),
                "x_m": float(x),
                "x_dot_mps": float(x_dot),
                "theta_rad": float(theta),
                "theta_deg": float(np.degrees(theta)),
                "theta_dot_radps": float(theta_dot),
                "theta_dot_degps": float(np.degrees(theta_dot)),
                "disturbance_force_n": float(disturbance),
                "error_rad": float(pid_terms["error"]),
                "error_deg": float(np.degrees(pid_terms["error"])),
                "p_term": float(pid_terms["p_term"]),
                "i_term": float(pid_terms["i_term"]),
                "d_term": float(pid_terms["d_term"]),
                "control_output_n": float(pid_terms["output"]),
            }
        )

    def save_csv(self, path: Path) -> None:
        if not self.rows:
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(self.rows[0].keys()))
            writer.writeheader()
            writer.writerows(self.rows)

