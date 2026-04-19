"""Real-time matplotlib plotter + gain tuning sliders."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Dict, List

import numpy as np

try:
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider
except Exception:  # pragma: no cover - optional when running headless
    plt = None
    Slider = None


@dataclass
class PlotConfig:
    window_seconds: float = 10.0
    max_points: int = 1200


