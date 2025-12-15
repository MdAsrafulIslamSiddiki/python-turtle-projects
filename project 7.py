from turtle import *
from colorsys import *

bgcolor('black')
setup(800,800)
tracer(10)
width(2)
for i in range(25):
    for j in range(15):
        color(hsv_to_rgb(j/15,i/25,1))
        rt(90)
        circle(200-i*4,90)
        lt(90)
        circle(200-i*4,90)
        rt(180)
        circle(50,24)
hideturtle()
done()