import turtle 
#creating canvas
turtle.Screen().bgcolor("pink")
Sc = turtle.Screen()
Sc.setup(400,300)
turtle.title("Welcome to turtle window")
x = turtle.Turtle()
for i in range(3):
    x.forward(100)
    x.left(120)
    i = i + 1
x.penup()
x.right(200)
x.forward(50)
x.pendown()
for i in range(4):
    x.forward(100)
    x.left(90)
    i = i + 1
x.penup()
x.right(50)
x.forward(100)
x.pendown()
for i in range(5):
    x.forward(100)
    x.left(72)
    i = i + 1
turtle.done()
