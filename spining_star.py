import turtle

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")
t.pencolor("yellow")

for i in range(36):
    for _ in range(5):
        t.forward(100)
        t.right(144)
        t.right(10) 
turtle.done()  

