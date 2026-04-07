"""Nonlinear inverted pendulum physics and integrators."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

import numpy as np

try:
    from scipy import linalg
except Exception:  # pragma: no cover - optional dependency
    linalg = None


@dataclass
class PendulumParams:
    """Physical parameters for a cart-pole system."""

    gravity: float = 9.81
    cart_mass: float = 1.0
    pole_mass: float = 0.2
    pole_length: float = 0.5
    cart_friction: float = 0.05


