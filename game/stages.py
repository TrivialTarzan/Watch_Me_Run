"""Stage descriptions. To add a stage or an enemy, add data here - no new code needed."""

from dataclasses import dataclass


@dataclass(frozen=True)
class EnemyType:
    frames: tuple[str, ...]  # paths inside assets/images
    # The point that stays still when animation frames have different sizes
    anchor: str = "midbottom"


@dataclass(frozen=True)
class Stage:
    # With many backgrounds, every jump switches to the next one
    backgrounds: tuple[str, ...]
    enemy: EnemyType
    ground_y: int
    spawn_interval: float = 4.5
    mirror_background: bool = False  # for pictures whose edges do not match
    can_fly: bool = False  # True: move freely with W/S, no gravity


DEMON = EnemyType(
    frames=tuple(f"Enemies/Demon/demon_{i}.png" for i in range(1, 5)),
    anchor="bottomleft",
)
EYE = EnemyType(frames=("Enemies/Eye/eye_fire2.png", "Enemies/Eye/eye_fire3.png"))
BAT = EnemyType(frames=("Enemies/Bat/bat_1.png", "Enemies/Bat/bat_2.png"))

STAGES = (
    Stage(
        backgrounds=("BG_and_else/concepts_1.png",),
        mirror_background=True,
        enemy=DEMON,
        ground_y=330,
    ),
    Stage(
        backgrounds=tuple(f"BG_and_else/BG_stage_2/BG_{i}.png" for i in range(1, 11)),
        enemy=EYE,
        ground_y=370,
    ),
    Stage(
        backgrounds=("BG_and_else/BG.png",),
        mirror_background=True,
        enemy=BAT,
        ground_y=370,
        can_fly=True,
    ),
)
