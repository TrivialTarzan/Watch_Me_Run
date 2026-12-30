"""Screens of the game. Each scene handles its own events, logic and drawing.

To switch the screen, a scene puts the new one in `next_scene`.
"""

import pygame

from game import settings
from game.enemy import Enemy
from game.player import Controls, Player

TITLE_FONT = "Them People.ttf"
TEXT_FONT = "LIQUIDISMPART2.TTF"


class Scene:
    def __init__(self, assets, audio, stage):
        self.assets = assets
        self.audio = audio
        self.stage = stage
        self.next_scene = None

    def switch_to(self, scene_class):
        self.next_scene = scene_class(self.assets, self.audio, self.stage)

    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, screen):
        raise NotImplementedError


class MessageScene(Scene):
    """Text on the menu background. Pressing and releasing space starts the game."""

    lines = ()  # (text, font name, font size, color, y)
    input_delay = 0.0

    def __init__(self, assets, audio, stage):
        super().__init__(assets, audio, stage)
        self._age = 0.0
        self._space_pressed = False
        self._background = assets.background("BG_and_else/menu_BG.png")
        self._texts = []
        for text, font, size, color, y in self.lines:
            image = assets.font(font, size).render(text, False, color)
            rect = image.get_rect(center=(settings.WIDTH // 2, y))
            self._texts.append((image, rect))

    def handle_event(self, event):
        if self._age < self.input_delay or getattr(event, "key", None) != pygame.K_SPACE:
            return
        # A release counts only after a press made on this screen. This way
        # a key held since the previous screen does nothing.
        if event.type == pygame.KEYDOWN:
            self._space_pressed = True
        elif event.type == pygame.KEYUP and self._space_pressed:
            self.switch_to(PlayScene)

    def update(self, dt):
        self._age += dt

    def draw(self, screen):
        screen.blit(self._background, (0, 0))
        screen.blits(self._texts)


class MenuScene(MessageScene):
    lines = (
        ("Watch   Me   Run", TITLE_FONT, 50, settings.BLACK, 140),
        ("Just run", TEXT_FONT, 30, settings.RED, 200),
        ("Press space to continue", TEXT_FONT, 30, settings.ORANGE, 240),
    )


class GameOverScene(MessageScene):
    lines = (
        ("Life hurts a lot more", TEXT_FONT, 40, settings.BLACK, 170),
        ("than death", TEXT_FONT, 40, settings.BLACK, 220),
    )
    input_delay = settings.RESTART_DELAY


class PlayScene(Scene):
    def __init__(self, assets, audio, stage):
        super().__init__(assets, audio, stage)
        self.player = Player(assets, stage)
        self.enemies = pygame.sprite.Group()
        self._time_to_spawn = stage.spawn_interval
        self._backgrounds = [assets.background(path) for path in stage.backgrounds]
        self._background_index = 0
        audio.play_music()

    def update(self, dt):
        if self.player.update(dt, Controls.from_keyboard()):
            self.audio.play_jump()
            self._background_index = (self._background_index + 1) % len(self._backgrounds)
        self._spawn_enemies(dt)
        self.enemies.update(dt)
        # Compares visible pixels, not rectangles
        if pygame.sprite.spritecollideany(
            self.player, self.enemies, pygame.sprite.collide_mask
        ):
            self.switch_to(GameOverScene)

    def _spawn_enemies(self, dt):
        self._time_to_spawn -= dt
        if self._time_to_spawn <= 0:
            self._time_to_spawn += self.stage.spawn_interval
            self.enemies.add(Enemy(self.assets, self.stage.enemy))

    def draw(self, screen):
        screen.blit(self._backgrounds[self._background_index], (0, 0))
        screen.blit(self.player.image, self.player.rect)
        self.enemies.draw(screen)
