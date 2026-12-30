"""Music and sound effects. The game stays silent if there is no audio device."""

import pygame

from game import settings


class Audio:
    def __init__(self):
        self.enabled = pygame.mixer.get_init() is not None
        if not self.enabled:
            return
        self._jump = pygame.mixer.Sound(settings.SOUNDS_DIR / "jump.wav")
        self._jump.set_volume(settings.JUMP_VOLUME)
        pygame.mixer.music.load(settings.SOUNDS_DIR / "BG_David_Renda.mp3")
        pygame.mixer.music.set_volume(settings.MUSIC_VOLUME)

    def play_music(self):
        """Start the music, unless it is already playing."""
        if self.enabled and not pygame.mixer.music.get_busy():
            pygame.mixer.music.play(loops=-1)

    def play_jump(self):
        if self.enabled:
            self._jump.play()
