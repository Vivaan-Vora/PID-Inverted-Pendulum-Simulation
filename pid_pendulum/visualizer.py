"""Pygame renderer for the inverted pendulum scene."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

import numpy as np

try:
    import pygame
except Exception:  # pragma: no cover - optional during headless tests
    pygame = None


@dataclass
class VisualConfig:
    width: int = 900
    height: int = 500
    cart_width: int = 120
    cart_height: int = 40
    pixels_per_meter: float = 180.0
    rod_pixels: int = 180
    target_fps: int = 60


class PendulumVisualizer:
    def __init__(self, cfg: VisualConfig, enabled: bool = True) -> None:
        self.cfg = cfg
        self.enabled = enabled and pygame is not None
        self.screen = None
        self.clock = None
        self.font = None

        if self.enabled:
            pygame.init()
            self.screen = pygame.display.set_mode((cfg.width, cfg.height))
            pygame.display.set_caption("PID Inverted Pendulum Simulation")
            self.clock = pygame.time.Clock()
            self.font = pygame.font.SysFont("Arial", 18)
        else:
            self.enabled = False

    def process_events(self) -> bool:
        if not self.enabled:
            return True
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        return True

