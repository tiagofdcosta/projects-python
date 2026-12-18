                                        # HIRST SPOT PAINTING
                        # Paint a 10 x 10 grid of dots on the screen

                # Install Colorgram
# python3 -m pip install colorgram.py


                # Import Librarys
import turtle as turtle_module
import random


                # Extract Colors from .jpg file
# import colorgram

# rgb_colors = []
# colors = colorgram.extract("hirst_painting.jpg", 30)
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color = (r, g, b)
#     rgb_colors.append(new_color)


                # Turtle Parameters
# print(rgb_colors)
turtle_module.colormode(255)                   # Configure Turtle to use RGB colors
cajo = turtle_module.Turtle()                  # Creates a turtle named cajo
cajo.speed("fastest")                          # Set Turtle speed
cajo.hideturtle()                              # Hide the Turtle from the screen

color_list = [(232, 225, 92), (210, 155, 113), (121, 174, 208), (215, 129, 169), (191, 77, 25), (222, 60, 121), (46, 103, 161), (196, 6, 72), (123, 189, 160), (37, 188, 114), (190, 165, 19), (14, 20, 60), (18, 29, 167), (235, 165, 197), (230, 223, 4), (193, 35, 122), (15, 185, 212), (146, 218, 192), (11, 41, 21), (105, 99, 200), (130, 217, 230), (43, 20, 15), (48, 131, 74), (174, 180, 225), (227, 79, 48), (193, 14, 7)]


                # Initial Turtle position
cajo.penup()
cajo.goto(150, -200)
cajo.setheading(225)                           # Start by facing the lower-right diagonal
cajo.forward(300)
cajo.setheading(0)
number_of_dots = 100


                # Painting
for dot_count in range(1, number_of_dots +1):
    cajo.dot(20, random.choice(color_list))
    cajo.forward(50)

    if dot_count % 10 == 0:
        cajo.setheading(90)
        cajo.forward(50)
        cajo.setheading(180)
        cajo.forward(500)
        cajo.setheading(0)

screen = turtle_module.Screen()
screen.exitonclick()
 
