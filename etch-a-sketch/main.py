from turtle import Turtle, Screen

tony = Turtle()
screen = Screen()



def move_forwards():
    tony.forward(10)

def move_backwards():
    tony.back(10)

def move_clockwise():
    tony.right(30)

def move_counter_clockwise():
    tony.left(30)

def clear_drawing():
    tony.clear()
    tony.penup()
    tony.home()
    tony.pendown()

screen.listen()

# BINDWING FORWARD TO KEY "W"
screen.onkey(key="w", fun=move_forwards)
# BINDWING BACKWARD TO KEY "S"
screen.onkey(key="s", fun=move_backwards)
# BINDWING COUNTER-CLOCKWISE TO KEY "A"
screen.onkey(key="a", fun=move_counter_clockwise)
# BINDWING CLOCKWISE TO KEY "D"
screen.onkey(key="d", fun=move_clockwise)
# BINDWING CLEAR DRAWING TO KEY "C"
screen.onkey(key="c", fun=clear_drawing)

screen.exitonclick()
