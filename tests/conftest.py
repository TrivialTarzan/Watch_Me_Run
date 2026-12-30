import os
import sys
from pathlib import Path

# No window and no sound during tests; must be set before pygame starts
os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame
import pytest

from game import settings
from game.assets import Assets
from game.audio import Audio


@pytest.fixture(scope="session")
def screen():
    pygame.init()
    yield pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
    pygame.quit()


@pytest.fixture(scope="session")
def assets(screen):
    return Assets()


@pytest.fixture
def audio(screen):
    yield Audio()
    pygame.mixer.music.stop()
