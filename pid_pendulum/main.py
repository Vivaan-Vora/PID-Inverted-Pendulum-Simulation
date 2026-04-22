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


