"""Enemies. Each class is one way of moving."""

import math
import random

import pygame

from game import settings


class Enemy(pygame.sprite.Sprite):
    """Flies straight to the left."""

    speed = settings.FLY_SPEED

    def __init__(self, assets, enemy_type, bottom, pace=1.0):
        super().__init__()
        self._anchor = enemy_type.anchor
        self._frames = assets.frames(enemy_type.frames, enemy_type.scale)
        self._pace = pace
        self._time = 0.0
        self._position = pygame.Vector2(settings.ENEMY_SPAWN_X, bottom)
        self._velocity = pygame.Vector2(-self.speed * pace, 0)
        self._refresh_image()

    def update(self, dt, target):
        """Move the enemy. `target` is the center of the player."""
        self._time += dt
        self._think(dt, target)
        self._position += self._velocity * dt
        self._refresh_image()
        if self.rect.right < 0 or self.rect.top > settings.HEIGHT:
            self.kill()

    def _think(self, dt, target):
        """Change the velocity, if this enemy wants to."""

    def _frame(self):
        index = int(self._time * settings.ENEMY_ANIMATION_FPS)
        return self._frames[index % len(self._frames)]

    def _refresh_image(self):
        frame = self._frame()
        self.image = frame.image
        self.mask = frame.mask
        self.rect = self.image.get_rect(**{self._anchor: self._position})


class AttackingEnemy(Enemy):
    """Comes closer, gives a warning and then attacks."""

    warning_x = 0
    warning_time = 0.0

    def __init__(self, *args, **kwargs):
        self._state = "coming"
        self._warning_left = self.warning_time
        super().__init__(*args, **kwargs)

    def _think(self, dt, target):
        if self._state == "coming" and self._position.x <= self.warning_x:
            self._state = "warning"
            self._velocity.update(-settings.WARNING_SPEED, 0)
        elif self._state == "warning":
            self._warning_left -= dt
            if self._warning_left <= 0:
                self._state = "attack"
                self._velocity = self._attack_velocity(target) * self._pace

    def _attack_velocity(self, target):
        raise NotImplementedError


class ChargingEnemy(AttackingEnemy):
    """Spreads its wings as a warning, then folds them and rushes forward.

    Needs an enemy type with 4 frames, like the demon.
    """

    speed = settings.CHARGER_SPEED
    warning_x = settings.CHARGE_WARNING_X
    warning_time = settings.CHARGE_WARNING_TIME
    warning_frame = 3
    attack_frame = 1

    def _attack_velocity(self, target):
        return pygame.Vector2(-settings.CHARGE_SPEED, 0)

    def _frame(self):
        if self._state == "warning":
            return self._frames[self.warning_frame]
        if self._state == "attack":
            return self._frames[self.attack_frame]
        return super()._frame()


class AimingEnemy(AttackingEnemy):
    """Stops and blinks as a warning, then flies to where the player is."""

    warning_x = settings.AIM_WARNING_X
    warning_time = settings.AIM_WARNING_TIME

    def _attack_velocity(self, target):
        direction = pygame.Vector2(target) - self.rect.center
        if not direction:
            direction.x = -1
        direction.scale_to_length(settings.AIM_SPEED)
        # Never fly back to the right or hang in the air
        direction.x = min(direction.x, -settings.FLY_SPEED)
        return direction

    def _refresh_image(self):
        super()._refresh_image()
        blink = int(self._warning_left * settings.BLINKS_PER_SECOND * 2) % 2
        if self._state == "warning" and blink:
            self.image = self.mask.to_surface(setcolor="white", unsetcolor=(0, 0, 0, 0))


class DriftingEnemy(Enemy):
    """Wanders up and down on its way to the left."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._velocity.x = -random.uniform(*settings.DRIFT_SPEED_X) * self._pace
        self._velocity.y = random.uniform(*settings.DRIFT_SPEED_Y)
        self._velocity.y *= random.choice((-1, 1))

    def _think(self, dt, target):
        if random.random() < settings.DRIFT_TURNS_PER_SECOND * dt:
            self._velocity.y *= -1
        if self.rect.bottom >= settings.DRIFT_BOTTOM_LIMIT:
            self._velocity.y = -math.fabs(self._velocity.y)
        elif self.rect.top <= settings.DRIFT_TOP_LIMIT:
            self._velocity.y = math.fabs(self._velocity.y)
