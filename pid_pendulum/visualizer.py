"""Pygame renderer for the inverted pendulum scene."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

import numpy as np

try:
    import pygame
except Exception:  # pragma: no cover - optional during headless tests
    pygame = None


