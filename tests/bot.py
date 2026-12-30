"""A bot that plays by looking ahead. It checks if a run can be survived at all."""

import copy

import pygame

from game.player import Controls

DT = 1 / 60
LOOK_AHEAD = 66  # frames
THINK_EVERY = 5  # frames
JUMPS = (40, 9, 3)  # how many frames to hold the key
WAITS = range(0, 50, 5)  # how many frames to wait before the jump
STAY, LEFT, RIGHT = {}, {"left": True}, {"right": True}


def _copy(sprite):
    clone = copy.copy(sprite)
    clone._Sprite__g = {}  # the copy does not belong to any group
    clone._position = sprite._position.copy()
    if hasattr(sprite, "_velocity"):
        clone._velocity = sprite._velocity.copy()
    return clone


def _survival_time(scene, plan):
    wait, jump, move = plan
    player = _copy(scene.player)
    enemies = [_copy(enemy) for enemy in scene.enemies]
    for frame in range(LOOK_AHEAD):
        player.update(DT, Controls(jump=wait <= frame < wait + jump, **move))
        for enemy in enemies:
            enemy.update(DT, player.rect.center)
            if player.rect.colliderect(enemy.rect) and pygame.sprite.collide_mask(
                player, enemy
            ):
                return frame
    return LOOK_AHEAD


def _best(scene, plans):
    best, best_time = None, -1
    for plan in plans:
        time = _survival_time(scene, plan)
        if time == LOOK_AHEAD:
            return plan
        if time > best_time:
            best, best_time = plan, time
    return best


def play(scene, monkeypatch, seconds):
    """Returns how long the bot survived."""
    plan, age = (0, 0, STAY), 0
    monkeypatch.setattr(
        Controls,
        "from_keyboard",
        lambda: Controls(jump=plan[0] <= age < plan[0] + plan[1], **plan[2]),
    )
    for frame in range(int(seconds / DT)):
        if frame % THINK_EVERY == 0 and scene.player.on_ground:
            # Prefers to stay in the middle of the left half
            x = scene.player.rect.centerx
            home = LEFT if x > 220 else RIGHT if x < 100 else STAY
            moves = [home, STAY, LEFT] + ([RIGHT] if x < 300 else [])
            plans = [(0, 0, move) for move in moves]
            plans += [(w, j, m) for m in moves for w in WAITS for j in JUMPS]
            plan, age = _best(scene, plans), 0
        scene.update(DT)
        age += 1
        if scene.next_scene:
            return frame * DT
    return seconds
