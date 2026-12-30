"""Loads images and fonts from disk. Each file is read only once."""

import pygame

from game import settings


class Assets:
    """Needs an open pygame window, because images are converted to its format."""

    def __init__(self):
        self._sprites = {}
        self._backgrounds = {}
        self._fonts = {}

    def sprite(self, path):
        if path not in self._sprites:
            image = pygame.image.load(settings.IMAGES_DIR / path)
            self._sprites[path] = image.convert_alpha()
        return self._sprites[path]

    def sprites(self, paths):
        return [self.sprite(path) for path in paths]

    def background(self, path):
        if path not in self._backgrounds:
            image = pygame.image.load(settings.IMAGES_DIR / path).convert()
            size = (settings.WIDTH, settings.HEIGHT)
            self._backgrounds[path] = pygame.transform.scale(image, size)
        return self._backgrounds[path]

    def font(self, name, size):
        if (name, size) not in self._fonts:
            self._fonts[name, size] = pygame.font.Font(settings.FONTS_DIR / name, size)
        return self._fonts[name, size]
