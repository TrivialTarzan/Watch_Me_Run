"""Loads images and fonts from disk. Each file is read only once."""

from typing import NamedTuple

import pygame

from game import settings


class Frame(NamedTuple):
    image: pygame.Surface
    mask: pygame.Mask  # the visible pixels, for collisions


class Assets:
    """Needs an open pygame window, because images are converted to its format."""

    def __init__(self):
        self._frames = {}
        self._backgrounds = {}
        self._fonts = {}

    def frame(self, path, scale=1.0):
        if (path, scale) not in self._frames:
            image = pygame.image.load(settings.IMAGES_DIR / path).convert_alpha()
            image = pygame.transform.scale_by(image, scale)
            mask = pygame.mask.from_surface(image)
            self._frames[path, scale] = Frame(image, mask)
        return self._frames[path, scale]

    def frames(self, paths, scale=1.0):
        return [self.frame(path, scale) for path in paths]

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
