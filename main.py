"""Turtle Race"""
import random
from turtle import Turtle, Screen

screen = Screen()
screen.setup(width=600, height=400)
screen.bgpic("bg_1.png")
user_guess = screen.textinput(title="Make a guess",
                              prompt="Which turtle will"
                                     " win the race? Enter"
                                     " color (Black, Violet, Indigo,"
                                     " Blue, Purple, Orange, Red): ").lower()

colors = ["black", "violet", "indigo", "blue", "purple", "orange", "red"]
y_coordinates = [-150, -100, -50, 0, 50, 100, 150]
turtle_list = []
start_race = False

for turtles in range(0, 7):
    my_turtle = Turtle(shape="turtle")
    my_turtle.color(colors[turtles])
    my_turtle.penup()
    my_turtle.goto(x=-280, y=y_coordinates[turtles])
    turtle_list.append(my_turtle)

if user_guess:
    start_race = True

while start_race:
    for tut in turtle_list:
        tut.speed(0)
        tut.forward(random.randint(0, 10))
        if tut.xcor() > 280:
            start_race = False
            wining_tut_color = tut.pencolor()
            if wining_tut_color == user_guess:
                screen.textinput(title="Winner",prompt="You Won!")
            else:
                screen.textinput(title="Looser",
                    prompt=f"You Loose!\n{wining_tut_color.upper()} Won!")

screen.exitonclick()
