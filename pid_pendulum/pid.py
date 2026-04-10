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


