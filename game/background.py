import pygame

from game import settings


class Background:
    """An endlessly scrolling picture, which can have a few color versions."""

    def __init__(self, assets, stage):
        self._images = [assets.background(path) for path in stage.backgrounds]
        if stage.mirror_background:
            self._images = [self._with_mirror(image) for image in self._images]
        self.index = 0
        self.offset = 0.0

    @staticmethod
    def _with_mirror(image):
        """Add a mirrored copy, so that the edges of the picture always match."""
        width, height = image.get_size()
        result = pygame.Surface((width * 2, height)).convert()
        result.blit(image, (0, 0))
        result.blit(pygame.transform.flip(image, True, False), (width, 0))
        return result

    def next_color(self):
        self.index = (self.index + 1) % len(self._images)

    def update(self, dt, pace):
        distance = settings.SCROLL_SPEED * pace * dt
        self.offset = (self.offset + distance) % self._images[0].get_width()

    def draw(self, screen):
        image = self._images[self.index]
        x = -int(self.offset)
        while x < settings.WIDTH:
            screen.blit(image, (x, 0))
            x += image.get_width()
