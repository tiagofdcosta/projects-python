"""Use the keyboard to draw on the screen with a turtle.

Press:
    W to move forward
    S to move backward
    A to turn left
    D to turn right 
    Press C to clear the drawing and return the turtle to its starting position.
"""

from turtle import Turtle, Screen

cajo = Turtle()
cajo.home()
cajo.setheading(0)

# Configure the drawing window.
screen = Screen()
screen.setup(width=600, height=600)

# Move the turtle to its starting position without drawing a line.
cajo.penup()
cajo.goto(-150, -150)
cajo.pendown()

# Define the keyboard actions for controlling the turtle.
def move_forwards():
    """Move the turtle forward by 10 units."""
    cajo.forward(10)


def move_backwards():
    """Move the turtle backward by 10 units."""
    cajo.backward(10)


def turn_left():
    """Turn the turtle 10 degrees to the left."""
    cajo.left(10)


def turn_right():
    """Turn the turtle 10 degrees to the right."""
    cajo.right(10)


def clear():
    """Clear the drawing and return the turtle to its starting position."""
    cajo.penup()
    cajo.clear()
    cajo.goto(100, -150)
    cajo.pendown()

# Listen for the specified keyboard keys and connect them to their actions.
screen.listen()
screen.onkey(move_forwards, "w")
screen.onkey(move_backwards, "s")
screen.onkey(turn_left, "a")
screen.onkey(turn_right, "d")
screen.onkey(clear, "c")

# Keep the window open until the user clicks it.
screen.exitonclick()
