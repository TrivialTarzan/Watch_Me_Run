import random

import bot
import pygame
import pytest

from game import app, settings
from game.audio import Audio
from game.background import Background
from game.director import Director
from game.enemy import AimingEnemy, Enemy
from game.player import Controls
from game.scenes import GameOverScene, MenuScene, PlayScene
from game.stages import DEMON, STAGES

DT = 1 / 60
PRESS = pygame.Event(pygame.KEYDOWN, key=pygame.K_SPACE)
RELEASE = pygame.Event(pygame.KEYUP, key=pygame.K_SPACE)


def hold(monkeypatch, **keys):
    monkeypatch.setattr(Controls, "from_keyboard", lambda: Controls(**keys))


def test_space_starts_the_game(assets, audio):
    menu = MenuScene(assets, audio, STAGES[0])
    menu.handle_event(PRESS)
    assert menu.next_scene is None
    menu.handle_event(RELEASE)
    assert isinstance(menu.next_scene, PlayScene)


def test_space_held_while_dying_does_not_restart(assets, audio):
    scene = GameOverScene(assets, audio, STAGES[0])
    scene.update(settings.RESTART_DELAY)
    scene.handle_event(RELEASE)
    assert scene.next_scene is None


def test_restart_works_only_after_a_delay(assets, audio):
    scene = GameOverScene(assets, audio, STAGES[0])
    scene.handle_event(PRESS)
    scene.handle_event(RELEASE)
    assert scene.next_scene is None
    scene.update(settings.RESTART_DELAY)
    scene.handle_event(PRESS)
    scene.handle_event(RELEASE)
    assert isinstance(scene.next_scene, PlayScene)


def test_music_starts_once(assets, audio, monkeypatch):
    starts = []
    play = pygame.mixer.music.play
    monkeypatch.setattr(
        pygame.mixer.music, "play", lambda **kw: (starts.append(1), play(**kw))
    )
    for _ in range(5):
        PlayScene(assets, audio, STAGES[0])
    assert len(starts) == 1


def test_game_works_without_audio_device(assets, monkeypatch):
    monkeypatch.setattr(pygame.mixer, "get_init", lambda: None)
    silent = Audio()
    silent.play_jump()
    PlayScene(assets, silent, STAGES[0]).update(DT)


@pytest.mark.parametrize("stage", STAGES[:2])
def test_standing_still_kills(screen, assets, audio, stage, monkeypatch):
    hold(monkeypatch)
    for seed in range(5):
        random.seed(seed)
        scene = PlayScene(assets, audio, stage)
        while not scene.next_scene:
            scene.update(DT)
            scene.draw(screen)
            assert scene.director.time < 6
        assert isinstance(scene.next_scene, GameOverScene)


@pytest.mark.parametrize("stage", STAGES[:2])
def test_run_can_be_survived(assets, audio, stage, monkeypatch):
    random.seed(1)
    seconds = settings.TIME_TO_FULL_DIFFICULTY + 10
    scene = PlayScene(assets, audio, stage)
    assert bot.play(scene, monkeypatch, seconds) == seconds


def test_flying_stage_can_be_played(screen, assets, audio, monkeypatch):
    random.seed(1)
    hold(monkeypatch, up=True)
    scene = PlayScene(assets, audio, STAGES[2])
    for _ in range(60 * 5):
        scene.update(DT)
        scene.draw(screen)
    assert scene.enemies


def test_difficulty_grows_and_new_patterns_appear():
    random.seed(1)
    director = Director(STAGES[1])

    def spawns_in(seconds):
        return [s for _ in range(int(seconds / DT)) for s in director.update(DT)]

    start = spawns_in(8)
    assert not any(spawn.behavior is AimingEnemy for spawn in start)
    spawns_in(settings.TIME_TO_FULL_DIFFICULTY)
    assert director.pace == settings.MAX_PACE
    end = spawns_in(30)
    assert any(spawn.behavior is AimingEnemy for spawn in end)
    assert len(end) / 30 > len(start) / 8


def test_transparent_corner_does_not_kill(assets, audio, monkeypatch):
    hold(monkeypatch)
    scene = PlayScene(assets, audio, STAGES[0])
    enemy = Enemy(assets, DEMON, 330)
    monkeypatch.setattr(enemy, "update", lambda dt, target: None)
    # Bottom right corner of the demon image is empty
    enemy.rect.bottomright = scene.player.rect.move(12, 0).bottomleft
    scene.enemies.add(enemy)
    assert enemy.rect.colliderect(scene.player.rect)
    scene.update(DT)
    assert scene.next_scene is None


def test_each_jump_changes_stage_2_background_once(assets, audio, monkeypatch):
    hold(monkeypatch, jump=True)
    scene = PlayScene(assets, audio, STAGES[1])
    for _ in range(40):
        scene.update(DT)
    assert scene.background.index == 1


@pytest.mark.parametrize("stage", STAGES)
def test_background_scrolls_without_gaps(screen, assets, stage):
    background = Background(assets, stage)
    pink = (255, 0, 255)
    seen = set()
    for _ in range(60 * 10):
        background.update(DT, pace=1)
        seen.add(int(background.offset))
        screen.fill(pink)
        background.draw(screen)
        assert screen.get_at((0, 200))[:3] != pink
        assert screen.get_at((settings.WIDTH - 1, 200))[:3] != pink
    assert len(seen) > 500


def test_main_loop_runs_and_quits(screen, monkeypatch):
    frames = iter([[], [PRESS], [RELEASE], [], [pygame.Event(pygame.QUIT)]])
    monkeypatch.setattr(pygame.event, "get", lambda: next(frames))
    monkeypatch.setattr(pygame, "quit", lambda: None)  # other tests need pygame
    app.run(STAGES[0])
