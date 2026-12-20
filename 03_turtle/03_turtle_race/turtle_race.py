import random
from turtle import Turtle, Screen


# Create the race window and set its width and height.
screen = Screen()
screen.setup(width=500, height=300)

is_race_on = False                                                                      # Track whether the race should continue.
turtle_colors = ["red", "orange", "yellow", "green", "blue", "purple"]                  # These colors are used for the turtles and accepted bets.

# Keep asking until the user enters a valid color or cancels the dialog.
while True:
    user_bet = screen.textinput(
        title="Make your bet!",
        prompt=f"Enter a color: {', '.join(turtle_colors)}",
    )

    # Close the window if the user cancels the input dialog.
    if user_bet is None:
        screen.bye()
        break

    user_bet = user_bet.lower().strip()                                                 # Ignore capitalization and surrounding spaces in the entered color.

    # Start the race only when the bet matches one of the turtle colors.
    if user_bet in turtle_colors:
        is_race_on = True
        break

y_positions = [-70, -40, -10, 20, 50, 80]                                               # Set a separate vertical starting position for each turtle.
all_turtles = []                                                                        # Keep references to all turtles so they can be moved during the race.

# Create and position one turtle for each color.
for turtle_index in range(len(turtle_colors)):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(turtle_colors[turtle_index])
    new_turtle.penup()
    new_turtle.setheading(0)                                                             # Point each turtle to the right, along the positive x-axis.
    new_turtle.goto(x=-180, y=y_positions[turtle_index])
    all_turtles.append(new_turtle)

# Ensure the race starts when a valid bet was entered.
if user_bet:
    is_race_on = True

# Move the turtles until one crosses the finish line.
while is_race_on:
    for turtle in all_turtles:
        # Check whether this turtle has reached the finish line.
        if turtle.xcor() > 250:
            is_race_on = False
            # Read the winning turtle's color to determine the result.
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                result_message = f"You've Won! The {winning_color} turtle is the winner."
            else:
                result_message = f"You Lose! The {winning_color} turtle is the winner."

            # Display the result in the race window without showing the writer turtle.
            result_turtle = Turtle()
            result_turtle.hideturtle()
            result_turtle.penup()
            result_turtle.goto(30, -130)
            result_turtle.write(
                result_message,
                align="center",
                font=("Arial", 16, "bold"),
            )
            # Stop checking other turtles once a winner has been found.
            break
        rand_distance = random.randint(0, 10)                                                    # Move this turtle forward by a random distance for this turn.
        turtle.forward(rand_distance)

screen.exitonclick()                                                                             # Keep the window open until the user clicks it.
