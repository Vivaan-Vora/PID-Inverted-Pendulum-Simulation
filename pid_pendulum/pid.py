"""Manual PID controller implementation with practical features."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Tuple

import numpy as np


@dataclass
class PIDConfig:
    kp: float
    ki: float
    kd: float
    setpoint: float = 0.0
    output_limits: Tuple[float, float] = (-25.0, 25.0)
    integral_limits: Tuple[float, float] = (-10.0, 10.0)
    derivative_filter_tau: float = 0.03
    anti_windup_gain: float = 0.6


class PIDController:
    """PID controller with anti-windup and derivative filtering."""

    def __init__(self, cfg: PIDConfig) -> None:
        self.cfg = cfg
        self.integral = 0.0
        self.prev_error = 0.0
        self.prev_measurement = 0.0
        self.filtered_derivative = 0.0
        self.initialized = False
        self.last_terms: Dict[str, float] = {
            "error": 0.0,
            "p_term": 0.0,
            "i_term": 0.0,
            "d_term": 0.0,
            "output": 0.0,
        }

    def set_gains(self, kp: float, ki: float, kd: float) -> None:
        self.cfg.kp = float(kp)
        self.cfg.ki = float(ki)
        self.cfg.kd = float(kd)

    def reset(self) -> None:
        self.integral = 0.0
        self.prev_error = 0.0
        self.prev_measurement = 0.0
        self.filtered_derivative = 0.0
        self.initialized = False

