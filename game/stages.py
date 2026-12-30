"""Stage descriptions. To add a stage, an enemy or a pattern, add data here."""

from dataclasses import dataclass

from game.enemy import AimingEnemy, ChargingEnemy, DriftingEnemy, Enemy


@dataclass(frozen=True)
class EnemyType:
    frames: tuple[str, ...]  # paths inside assets/images
    # The point that stays still when animation frames have different sizes
    anchor: str = "midbottom"
    scale: float = 1.0


@dataclass(frozen=True)
class Spawn:
    enemy: EnemyType
    behavior: type[Enemy]
    height: int = 0  # above the ground
    delay: float = 0.0  # seconds from the start of the pattern


@dataclass(frozen=True)
class Pattern:
    """A group of enemies that has to be avoided in one particular way."""

    spawns: tuple[Spawn, ...]
    from_time: float = 0.0  # seconds of the run after which it can appear

    @property
    def length(self):
        return max(spawn.delay for spawn in self.spawns)


@dataclass(frozen=True)
class Stage:
    # With many backgrounds, every jump switches to the next one
    backgrounds: tuple[str, ...]
    patterns: tuple[Pattern, ...]
    ground_y: int
    mirror_background: bool = False  # for pictures whose edges do not match
    can_fly: bool = False  # True: move freely with W/S, no gravity


DEMON = EnemyType(
    frames=tuple(f"Enemies/Demon/demon_{i}.png" for i in range(1, 5)),
    anchor="bottomleft",
)
EYE = EnemyType(
    frames=("Enemies/Eye/eye_fire2.png", "Enemies/Eye/eye_fire3.png"),
    scale=1.5,
)
BAT = EnemyType(frames=("Enemies/Bat/bat_1.png", "Enemies/Bat/bat_2.png"))

# Eye heights. A standing player is hit only by LOW ones, a jumping one by all.
LOW = 2
MIDDLE = 60
HIGH = 170


def eye(height, delay=0.0):
    return Spawn(EYE, Enemy, height, delay)


STAGES = (
    Stage(
        backgrounds=("BG_and_else/concepts_1.png",),
        mirror_background=True,
        ground_y=330,
        patterns=(
            Pattern((Spawn(DEMON, ChargingEnemy),)),
            Pattern(
                (Spawn(DEMON, ChargingEnemy), Spawn(DEMON, ChargingEnemy, delay=1.0)),
                from_time=15,
            ),
        ),
    ),
    Stage(
        backgrounds=tuple(f"BG_and_else/BG_stage_2/BG_{i}.png" for i in range(1, 11)),
        ground_y=370,
        patterns=(
            # Jump over
            Pattern((eye(LOW),)),
            # Stay on the ground, then jump
            Pattern((eye(MIDDLE), eye(LOW, delay=0.6))),
            # A low jump between the eyes
            Pattern((eye(LOW), eye(HIGH)), from_time=8),
            # A long jump
            Pattern((eye(LOW), eye(LOW, delay=0.18)), from_time=8),
            # Get out of the way
            Pattern((Spawn(EYE, AimingEnemy, 150),), from_time=15),
        ),
    ),
    Stage(
        backgrounds=("BG_and_else/BG.png",),
        mirror_background=True,
        ground_y=370,
        can_fly=True,
        patterns=(Pattern((Spawn(BAT, DriftingEnemy, 60),)),),
    ),
)
