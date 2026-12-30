import random

import pygame
import pytest

from game import settings
from game.enemy import Enemy
from game.player import Controls, Player
from game.stages import DEMON, STAGES

DT = 1 / 60
GROUND_STAGE, _, FLYING_STAGE = STAGES


def jump_height(assets, fps, hold_time=1.0):
    player = Player(assets, GROUND_STAGE)
    time = 1 / fps
    assert player.update(1 / fps, Controls(jump=True))
    highest = player.rect.bottom
    while not player.on_ground:
        assert not player.update(1 / fps, Controls(jump=time < hold_time))
        time += 1 / fps
        highest = min(highest, player.rect.bottom)
    assert player.rect.bottom == GROUND_STAGE.ground_y
    return GROUND_STAGE.ground_y - highest


@pytest.mark.parametrize("fps", [30, 60, 144])
def test_jump_height_does_not_depend_on_frame_rate(assets, fps):
    assert jump_height(assets, fps) == pytest.approx(230, abs=5)


def test_short_press_gives_a_low_jump(assets):
    assert 40 < jump_height(assets, 60, hold_time=0.05) < 120


def test_held_key_jumps_once_but_early_press_is_remembered(assets):
    player = Player(assets, GROUND_STAGE)
    jumps = sum(player.update(DT, Controls(jump=True)) for _ in range(120))
    assert jumps == 1

    player = Player(assets, GROUND_STAGE)
    player.update(DT, Controls(jump=True))
    while player._speed_y < 0 or player.rect.bottom < GROUND_STAGE.ground_y - 15:
        player.update(DT, Controls())
    assert not player.update(DT, Controls(jump=True))
    assert any(player.update(DT, Controls()) for _ in range(5))


@pytest.mark.parametrize("stage", STAGES)
@pytest.mark.parametrize("side", ["left", "right"])
def test_player_stays_on_screen(screen, assets, stage, side):
    player = Player(assets, stage)
    for _ in range(600):
        player.update(DT, Controls(**{side: True, "up": True}))
        assert screen.get_rect().contains(player.rect)


def test_player_flies_only_in_flying_stage(assets):
    for stage in (GROUND_STAGE, FLYING_STAGE):
        player = Player(assets, stage)
        for _ in range(30):
            player.update(DT, Controls(up=True))
        assert player.on_ground is not stage.can_fly


def test_enemy_keeps_its_anchor_and_hitbox_when_frames_change(assets):
    random.seed(1)
    enemy = Enemy(assets, DEMON)
    sizes = set()
    for _ in range(120):
        enemy.update(DT)
        sizes.add(enemy.rect.size)
        assert enemy.rect.size == enemy.image.get_size() == enemy.mask.get_size()
        assert enemy.rect.bottomleft == pytest.approx(tuple(enemy._position), abs=1)
    assert len(sizes) == 4


@pytest.mark.parametrize("stage", STAGES)
def test_enemy_crosses_the_screen_and_disappears(assets, stage):
    random.seed(1)
    group = pygame.sprite.Group()
    for _ in range(20):
        group.add(Enemy(assets, stage.enemy))
    for _ in range(60 * 15):
        group.update(DT)
        for enemy in group:
            assert enemy.rect.top > 0 and enemy.rect.bottom < settings.HEIGHT + 10
    assert not group


def test_images_are_loaded_once(assets, monkeypatch):
    Enemy(assets, DEMON)

    def fail(*args):
        raise AssertionError("image loaded from disk again")

    monkeypatch.setattr(pygame.image, "load", fail)
    Enemy(assets, DEMON)
