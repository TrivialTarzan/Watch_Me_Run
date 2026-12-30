import random

import pygame
import pytest

from game import settings
from game.enemy import AimingEnemy, ChargingEnemy, DriftingEnemy, Enemy
from game.player import Controls, Player
from game.stages import DEMON, EYE, STAGES

DT = 1 / 60
TARGET = (60, 355)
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


def test_images_are_loaded_once(assets, monkeypatch):
    Enemy(assets, DEMON, 330)

    def fail(*args):
        raise AssertionError("image loaded from disk again")

    monkeypatch.setattr(pygame.image, "load", fail)
    Enemy(assets, DEMON, 330)


def test_hitbox_follows_the_animation(assets):
    enemy = Enemy(assets, DEMON, 330)
    sizes = set()
    for _ in range(60):
        enemy.update(DT, TARGET)
        sizes.add(enemy.rect.size)
        assert enemy.rect.size == enemy.image.get_size() == enemy.mask.get_size()
        assert enemy.rect.bottom == 330
    assert len(sizes) == 4


@pytest.mark.parametrize("behavior", [Enemy, ChargingEnemy, AimingEnemy, DriftingEnemy])
def test_every_enemy_leaves_the_screen(assets, behavior):
    random.seed(1)
    group = pygame.sprite.Group(behavior(assets, DEMON, 330) for _ in range(10))
    for _ in range(60 * 10):
        group.update(DT, TARGET)
    assert not group


def test_demon_warns_before_it_charges(assets):
    demon = ChargingEnemy(assets, DEMON, 330)
    speeds = []
    for _ in range(150):
        x = demon._position.x
        demon.update(DT, TARGET)
        speeds.append((x - demon._position.x) / DT)
    slow = [s for s in speeds if s < 50]
    assert len(slow) * DT == pytest.approx(settings.CHARGE_WARNING_TIME, abs=0.05)
    assert speeds[-1] == pytest.approx(settings.CHARGE_SPEED, abs=1)


@pytest.mark.parametrize("target", [(60, 355), (400, 355), (60, 140)])
def test_aiming_eye_flies_through_the_place_where_player_was(assets, target):
    eye = AimingEnemy(assets, EYE, 220)
    hit = False
    for _ in range(240):
        eye.update(DT, target)
        hit = hit or eye.rect.collidepoint(target)
    assert hit
