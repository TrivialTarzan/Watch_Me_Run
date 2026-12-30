import random

import pygame

from game import settings


class Enemy(pygame.sprite.Sprite):
    """Flies to the left and drifts up and down, changing its mind at random."""

    def __init__(self, assets, enemy_type):
        super().__init__()
        self._anchor = enemy_type.anchor
        self._frames = assets.sprites(enemy_type.frames)
        self._animation_time = 0.0
        self._position = pygame.Vector2(
            random.randint(*settings.ENEMY_SPAWN_X),
            random.randint(*settings.ENEMY_SPAWN_Y),
        )
        self._speed_x = random.uniform(*settings.ENEMY_SPEED_X)
        self._speed_y = random.uniform(*settings.ENEMY_SPEED_Y)
        self._direction_y = random.choice((-1, 1))
        self._refresh_image()

    def update(self, dt):
        self._change_mind(dt)
        self._position.x -= self._speed_x * dt
        self._position.y += self._direction_y * self._speed_y * dt
        self._animation_time += dt
        self._refresh_image()
        if self.rect.right < 0:
            self.kill()

    def _change_mind(self, dt):
        chance = settings.ENEMY_CHANGES_PER_SECOND * dt
        if random.random() < chance:
            self._speed_x = random.uniform(*settings.ENEMY_SPEED_X)
        if random.random() < chance:
            self._direction_y *= -1
        if self.rect.bottom >= settings.ENEMY_BOTTOM_LIMIT:
            self._direction_y = -1
        elif self.rect.top <= settings.ENEMY_TOP_LIMIT:
            self._direction_y = 1

    def _refresh_image(self):
        index = int(self._animation_time * settings.ENEMY_ANIMATION_FPS)
        self.image = self._frames[index % len(self._frames)]
        self.rect = self.image.get_rect(**{self._anchor: self._position})
        self.mask = pygame.mask.from_surface(self.image)
