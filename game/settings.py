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
ENEMY_SPAWN_X = (900, 1100)
ENEMY_SPAWN_Y = (280, 330)
ENEMY_SPEED_X = (120, 300)
ENEMY_SPEED_Y = (60, 180)
ENEMY_TOP_LIMIT = 50
ENEMY_BOTTOM_LIMIT = 400
ENEMY_CHANGES_PER_SECOND = 1  # average rate of random speed/direction changes

# Ignore the keyboard for a moment after death, so that nobody restarts by accident
RESTART_DELAY = 0.4

MUSIC_VOLUME = 0.2
JUMP_VOLUME = 0.1

BLACK = (0, 0, 0)
RED = (255, 0, 0)
ORANGE = (255, 70, 0)
