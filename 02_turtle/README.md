# Hirst Painting

A Python program that uses `turtle` to draw a 10 × 10 grid of colorful dots, randomly selected from a palette (.jpg file).

## How It Works

- Configures `turtle` to use RGB colors and defines a fixed color palette.
- Positions the turtle at the start of the grid.
- Draws 100 dots, choosing a random color for each one.
- Moves up after every ten dots to begin the next row.
- Uses the predefined palette; image-based color extraction is commented out.

## Run

Requires Python 3 with graphical support for `turtle`. From this folder, run:

```bash
python3 hirst_painting.py
```

Click the window to close it.
