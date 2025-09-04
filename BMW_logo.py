import turtle
def bmw():
    t=turtle.Turtle()
    t.speed(2)
    t.pensize(2)
    t.color("white")
    t.hideturtle()
    turtle.bgcolor("dark grey")

    t.penup()
    t.fd(100)
    t.lt(90)
    t.pendown()

    t.fillcolor("black")
    t.begin_fill()
    t.circle(120)
    t.end_fill()
 
    t.penup()
    t.lt(90)
    t.fd(40)
    t.lt(-90)
    t.pendown()
    t.fillcolor("white")
    t.begin_fill()
    t.circle(80)
    t.end_fill()

    t.color("yellow")
    t.fillcolor("light blue")
    t.begin_fill()
    t.lt(90)
    t.fd(82)
    t.lt(100)
    t.fd(82)
    t.lt(90)
    t.circle(80,82)
    t.end_fill()

    t.lt(88)
    t.fd(157)
    t.rt(90)
    t.begin_fill()
    t.circle(-80,82)
    t.rt(90)
    t.fd(82)
    t.rt(100)
    t.fd(82)
    t.end_fill()

    




    

bmw()
turtle.exitonclick()