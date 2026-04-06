"""Nonlinear inverted pendulum physics and integrators."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

import numpy as np

try:
    from scipy import linalg
except Exception:  # pragma: no cover - optional dependency
    linalg = None


