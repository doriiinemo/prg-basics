import figures
import turtle

window = turtle.Screen()
window.bgcolor("lightgreen")

pen = figures.pen
pen.speed(5)

def move(x, y):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()

move(-250, 200)
figures.draw_square(100)
move(100, 200)
figures.draw_square(60)

move(-250, -20)
figures.draw_triangle(100)
move(100, -20)
figures.draw_triangle(60)

move(-250, -120)
figures.draw_rectangle(150, 80)
move(100, -120)
figures.draw_rectangle(80, 40)

pen.hideturtle()
window.mainloop()
