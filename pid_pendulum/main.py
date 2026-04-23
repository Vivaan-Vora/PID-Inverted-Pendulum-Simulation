"""Entry point for PID-controlled inverted pendulum simulation."""

from __future__ import annotations

import argparse
import json
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Dict

import numpy as np

from logger import SimulationLogger
from physics import PendulumParams, compute_lqr_gain, integrate
from pid import PIDConfig, PIDController
from plotter import PlotConfig, RealTimePlotter
from visualizer import PendulumVisualizer, VisualConfig


def load_config(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def build_initial_state(cfg: Dict[str, Any], rng: np.random.Generator) -> np.ndarray:
    init = cfg["initial_conditions"]

    if init.get("randomize_angle", True):
        lo, hi = init.get("angle_deg_range", [-12.0, 12.0])
        angle_deg = float(rng.uniform(lo, hi))
    else:
        angle_deg = float(init.get("angle_deg", 5.0))

    state = np.array(
        [
            float(init.get("cart_position_m", 0.0)),
            float(init.get("cart_velocity_mps", 0.0)),
            float(np.deg2rad(angle_deg)),
            float(np.deg2rad(init.get("angular_velocity_deg_s", 0.0))),
        ],
        dtype=float,
    )
    return state


def disturbance_force(sim_time: float, cfg: Dict[str, Any]) -> float:
    if not cfg.get("enabled", True):
        return 0.0
    t0 = float(cfg.get("time_s", 6.0))
    dt = float(cfg.get("duration_s", 0.08))
    amp = float(cfg.get("force_n", 10.0))
    if t0 <= sim_time < t0 + dt:
        return amp
    return 0.0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="PID inverted pendulum simulation")
    parser.add_argument("--config", type=str, default="config.json", help="Path to JSON config")
    parser.add_argument("--headless", action="store_true", help="Disable pygame + interactive plots")
    parser.add_argument("--duration", type=float, default=None, help="Override run duration [s]")
    parser.add_argument("--seed", type=int, default=None, help="Override random seed")
    parser.add_argument("--no-realtime", action="store_true", help="Run as fast as possible")
    parser.add_argument(
        "--save-plot",
        type=str,
        default=None,
        help="Save a static summary plot at the end of the run",
    )
    return parser.parse_args()


