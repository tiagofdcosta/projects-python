# Turtle Race

A graphical turtle racing game written in Python. The player bets on a turtle color and the first turtle to cross the finish line determines the result.

## Requirements

- Python 3
- Desktop environment with Tkinter support

## Run

```bash
python3 turtle_race.py
```

On Windows:

```bat
python turtle_race.py
```

## Usage

- Enter a turtle color: `red`, `orange`, `yellow`, `green`, `blue`, or `purple`
- Input is case-insensitive and ignores surrounding whitespace
- Invalid or empty colors are rejected
- Canceling the dialog closes the program
- Click the window to close it after the race

## How It Works

### Setup

- Creates a 500x300 pixel `Screen`
- Defines six colors and one starting `y` position per turtle
- Initializes the race state as `False`

### Bet Validation

- Opens a text-input dialog with `screen.textinput()`
- Repeats until the input matches a valid turtle color
- Normalizes input with `lower()` and `strip()`
- Starts the race after a valid bet
- Calls `screen.bye()` if the dialog is canceled

### Turtle Creation

- Creates six `Turtle` objects using the turtle shape
- Assigns each turtle a unique color
- Raises the pen to prevent drawing
- Points all turtles toward the right
- Places each turtle at `x=-180` on a separate lane
- Stores each turtle in `all_turtles`

### Race Loop

- Runs while `is_race_on` is `True`
- Moves every turtle in sequence by a random distance from `0` to `10`
- Checks whether a turtle's `x` coordinate is greater than `250`
- Stops the race when a turtle crosses this finish line
- Reads the winner's color with `pencolor()`

### Result

- Compares the winner's color with `user_bet`
- Displays a win or lose message at the bottom of the window
- Uses an invisible turtle to render the message
- Calls `screen.exitonclick()` to wait for a click before closing
