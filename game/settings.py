"""Constants shared by the whole game. Distances are in pixels, times in seconds."""

from pathlib import Path

TITLE = "Watch Me Run!"
WIDTH = 800
HEIGHT = 400
FPS = 60
MAX_FRAME_TIME = 0.05  # a longer frame (e.g. a dragged window) is cut to this

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
IMAGES_DIR = ASSETS_DIR / "images"
FONTS_DIR = ASSETS_DIR / "fonts"
SOUNDS_DIR = ASSETS_DIR / "sounds"

SCROLL_SPEED = 180  # of the background

# Player
PLAYER_START_X = 60
PLAYER_SPEED = 180
PLAYER_EDGE_MARGIN = 6
PLAYER_ANIMATION_FPS = 10
JUMP_SPEED = 1287  # a fully held jump is about 230 px high
JUMP_CUT_SPEED = 450  # releasing the key slows a rising player down to this
JUMP_BUFFER = 0.1  # a key pressed this long before landing still counts
GRAVITY = 3600

# Enemies
ENEMY_ANIMATION_FPS = 6.6
ENEMY_SPAWN_X = 850
FLY_SPEED = 330

# Attacking enemies: slow down for a warning, then attack
WARNING_SPEED = 20
CHARGER_SPEED = 260
CHARGE_WARNING_X = 560
CHARGE_WARNING_TIME = 0.6
CHARGE_SPEED = 520
AIM_WARNING_X = 640
AIM_WARNING_TIME = 0.7
AIM_SPEED = 560
BLINKS_PER_SECOND = 6

# Drifting enemies
DRIFT_SPEED_X = (150, 330)
DRIFT_SPEED_Y = (60, 180)
DRIFT_TURNS_PER_SECOND = 1
DRIFT_TOP_LIMIT = 50
DRIFT_BOTTOM_LIMIT = 370

# Difficulty
TIME_TO_FULL_DIFFICULTY = 45
MAX_PACE = 1.35  # how much faster everything is at full difficulty
FIRST_PATTERN_DELAY = 0.5
PATTERN_PAUSE = (2.0, 0.9)  # between patterns: at the start, at full difficulty

# Ignore the keyboard for a moment after death, so that nobody restarts by accident
RESTART_DELAY = 0.4

MUSIC_VOLUME = 0.2
JUMP_VOLUME = 0.1

BLACK = (0, 0, 0)
RED = (255, 0, 0)
ORANGE = (255, 70, 0)
