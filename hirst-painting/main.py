import turtle
from turtle import Turtle, Screen
import random
colors_list = [(230, 215, 101), (154, 80, 38), (244, 231, 236), (207, 159, 105), (181, 175, 18), (108, 165, 210), (25, 91, 160), (106, 176, 124), (194, 91, 105), (13, 37, 97), (72, 43, 23), (50, 121, 23), (187, 133, 150), (94, 192, 47), (106, 32, 54), (195, 94, 75), (25, 97, 25), (100, 120, 169), (180, 206, 170), (250, 169, 173), (24, 53, 110), (251, 171, 163), (149, 191, 244), (104, 60, 18), (81, 30, 46), (132, 79, 90), (18, 75, 105)]

turtle.colormode(255)
tony = Turtle()
tony.shape('turtle')
tony.fillcolor('blueviolet')
tony.speed(0)
tony.hideturtle()

tony.penup()
x_cor = -200
y_cor = -200
initial_position = tony.goto(x_cor, y_cor)
cycles = 0
while cycles <= 10:
    for i in range(10):
        tony.dot(20, random.choice(colors_list))
        tony.forward(50)
    cycles += 1
    y_cor += 50
    new_position = tony.goto(x_cor, y_cor)
tony.hideturtle()



my_screen = Screen()
my_screen.exitonclick()