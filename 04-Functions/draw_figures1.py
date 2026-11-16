import turtle
import figures

window = turtle.Screen()
window.bgcolor("lightgreen")

pen = figures.pen
pen.speed(5)

side_length = 100

figures.draw_square(side_length)

pen.hideturtle()
window.mainloop()
