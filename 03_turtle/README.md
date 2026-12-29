# Pong

A two-player Pong game built with Python's built-in `turtle` module.

## Requirements

- Python 3
- A desktop environment with Tkinter support

## Run

From this folder, run:

```bash
python3 main_pong.py
```

On Windows:

```bat
python main_pong.py
```

## Controls

| Player | Move up | Move down |
| --- | --- | --- |
| Left paddle | `Q` | `A` |
| Right paddle | `Up Arrow` | `Down Arrow` |

## How It Works

- `main_pong.py` creates the 800 × 600 game window and runs the main game loop.
- `paddle.py` defines the paddle shape and movement behavior.
- `ball.py` controls ball movement, wall and paddle rebounds, speed increase, and reset after a point.
- `scoreboard.py` displays and updates both players' scores.
- The ball accelerates slightly after each paddle hit.
- A player earns one point when the opponent misses the ball.
- Click the game window to close it after it reaches `screen.exitonclick()`.
