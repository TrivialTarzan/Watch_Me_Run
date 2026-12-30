"""Opens the window and runs the main loop."""

import argparse

import pygame

from game import settings
from game.assets import Assets
from game.audio import Audio
from game.scenes import MenuScene
from game.stages import STAGES


def run(stage):
    pygame.init()
    screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
    pygame.display.set_caption(settings.TITLE)
    clock = pygame.time.Clock()
    scene = MenuScene(Assets(), Audio(), stage)

    try:
        while True:
            dt = min(clock.tick(settings.FPS) / 1000, settings.MAX_FRAME_TIME)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                scene.handle_event(event)
            scene.update(dt)
            scene.draw(screen)
            pygame.display.flip()
            scene = scene.next_scene or scene
    finally:
        pygame.quit()


def main():
    parser = argparse.ArgumentParser(description="Watch Me Run")
    parser.add_argument(
        "--stage",
        type=int,
        choices=range(1, len(STAGES) + 1),
        default=1,
        help="stage to play (for testing)",
    )
    run(STAGES[parser.parse_args().stage - 1])
