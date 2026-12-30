from dataclasses import dataclass

import pygame

from game import settings


@dataclass(frozen=True)
class Controls:
    """What the player wants to do in the current frame."""

    left: bool = False
    right: bool = False
    up: bool = False
    down: bool = False
    jump: bool = False

    @classmethod
    def from_keyboard(cls):
        keys = pygame.key.get_pressed()
        return cls(
            left=keys[pygame.K_a],
            right=keys[pygame.K_d],
            up=keys[pygame.K_w],
            down=keys[pygame.K_s],
            jump=keys[pygame.K_SPACE],
        )


class Player(pygame.sprite.Sprite):
    def __init__(self, assets, stage):
        super().__init__()
        self._stage = stage
        self._walk = {
            side: assets.sprites(f"character/walk_{i}_{side}.png" for i in (1, 2))
            for side in ("left", "right")
        }
        self._jump = {
            side: assets.sprite(f"character/jump_{side}.png")
            for side in ("left", "right")
        }
        self._side = "right"
        self._animation_time = 0.0
        self._speed_y = 0.0
        self._jump_held = False
        self._time_since_press = float("inf")
        self._position = pygame.Vector2(settings.PLAYER_START_X, stage.ground_y)
        self._refresh_image()

    @property
    def on_ground(self):
        return self._position.y >= self._stage.ground_y

    def update(self, dt, controls):
        """Move the player. Returns True if a jump has just started."""
        self._move_sideways(dt, controls)
        jumped = False
        if self._stage.can_fly:
            self._fly(dt, controls)
        else:
            jumped = self._jump_if_asked(dt, controls)
            self._fall(dt)
        self._animation_time += dt
        self._refresh_image()
        return jumped

    def _move_sideways(self, dt, controls):
        direction = controls.right - controls.left
        if direction:
            self._side = "right" if direction > 0 else "left"
        margin = settings.PLAYER_EDGE_MARGIN + self.rect.width / 2
        x = self._position.x + direction * settings.PLAYER_SPEED * dt
        self._position.x = pygame.math.clamp(x, margin, settings.WIDTH - margin)

    def _jump_if_asked(self, dt, controls):
        """One press is one jump. The longer the key is held, the higher it goes."""
        self._time_since_press += dt
        if controls.jump and not self._jump_held:
            self._time_since_press = 0.0
        self._jump_held = controls.jump

        if self.on_ground and self._time_since_press <= settings.JUMP_BUFFER:
            self._time_since_press = float("inf")
            self._speed_y = -settings.JUMP_SPEED
            return True
        if not controls.jump:
            self._speed_y = max(self._speed_y, -settings.JUMP_CUT_SPEED)
        return False

    def _fly(self, dt, controls):
        direction = controls.down - controls.up
        y = self._position.y + direction * settings.PLAYER_SPEED * dt
        self._position.y = pygame.math.clamp(y, self.rect.height, self._stage.ground_y)

    def _fall(self, dt):
        # Using the average speed of the frame keeps jumps equal at any frame rate
        old_speed = self._speed_y
        self._speed_y += settings.GRAVITY * dt
        self._position.y += (old_speed + self._speed_y) / 2 * dt
        if self.on_ground:
            self._position.y = self._stage.ground_y
            self._speed_y = 0.0

    def _refresh_image(self):
        if self.on_ground:
            frames = self._walk[self._side]
            index = int(self._animation_time * settings.PLAYER_ANIMATION_FPS)
            self.image = frames[index % len(frames)]
        else:
            self.image = self._jump[self._side]
        self.rect = self.image.get_rect(midbottom=self._position)
        self.mask = pygame.mask.from_surface(self.image)
