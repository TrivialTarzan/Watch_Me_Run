"""Decides what attacks the player and when."""

import random

import pygame

from game import settings


class Director:
    def __init__(self, stage):
        self._stage = stage
        self._waiting = []  # [time left, spawn]
        self._time_to_pattern = settings.FIRST_PATTERN_DELAY
        self.time = 0.0

    @property
    def difficulty(self):
        """Grows from 0 to 1."""
        return min(self.time / settings.TIME_TO_FULL_DIFFICULTY, 1.0)

    @property
    def pace(self):
        return pygame.math.lerp(1.0, settings.MAX_PACE, self.difficulty)

    def update(self, dt):
        """Returns the spawns that are due now."""
        self.time += dt
        self._time_to_pattern -= dt
        if self._time_to_pattern <= 0:
            self._start(self._choose_pattern())

        for item in self._waiting:
            item[0] -= dt
        due = [spawn for left, spawn in self._waiting if left <= 0]
        self._waiting = [item for item in self._waiting if item[0] > 0]
        return due

    def _choose_pattern(self):
        known = [p for p in self._stage.patterns if p.from_time <= self.time]
        return random.choice(known)

    def _start(self, pattern):
        self._waiting += [[spawn.delay, spawn] for spawn in pattern.spawns]
        pause = pygame.math.lerp(*settings.PATTERN_PAUSE, self.difficulty)
        self._time_to_pattern = pattern.length + pause
