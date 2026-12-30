<h1 align="center">Watch Me Run</h1>
<h2 align="center">My first attempt at creating a 2D pixel-art game</h2>

<p align="center"><img src="sample images/sample_pic_1.png" alt="A chicken running from a demon in a dark forest" width="600"></p>

You are a chicken. Demons are coming. Just run.

**Work in progress:** the first two stages are playable. Scoring and moving between stages are still to come.

## About

I decided to take on this challenge to push myself out of my comfort zone and to master my skills in a language I'm passionate about. I am treating it primarily as a coding challenge, but I'll also try my best to make it, let's say, not unpleasant to look at.

## How to run

You need Python 3.10 or newer.

```
git clone https://github.com/TrivialTarzan/Watch_Me_Run.git
cd Watch_Me_Run
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

To choose a stage, use `python main.py --stage 2` or `--stage 3` (unfinished).

## Controls

| Key | Action |
| --- | --- |
| Space | start / jump (hold longer to jump higher) |
| A, D | move left / right |
| W, S | fly up / down (stage 3 only) |

## Code

| File | What it does |
| --- | --- |
| `game/app.py` | window and main loop |
| `game/scenes.py` | menu, gameplay and game over screens |
| `game/player.py`, `game/enemy.py` | characters |
| `game/stages.py` | descriptions of stages, enemies and their patterns |
| `game/director.py` | decides when enemies appear and how fast the game is |
| `game/background.py` | scrolling background |
| `game/assets.py`, `game/audio.py` | images, fonts and sound |
| `game/settings.py` | speeds, sizes and other numbers |

Run the tests with `pip install -r requirements-dev.txt` and `python -m pytest`.

## Credits

- Music: patrickdearteaga.com and David Renda, [Fesliyan Studios](https://www.fesliyanstudios.com/)
- Pixel enemies: Invalid.User
- Backgrounds: [edermunizz](https://edermunizz.itch.io/), Luis Zuno, [royal-naym](https://royal-naym.itch.io/)

## License

The code is in the public domain ([Unlicense](LICENSE)).

**This does not cover the `assets` and `sample images` folders.** The art, music and fonts belong to their authors and cannot be copied or reused in other projects without their permission.
