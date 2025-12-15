from turtle import *
import colorsys

bgcolor('#000')
tracer(5)
pensize(3)
h = 0.2
for i in range(700):
    c=colorsys.hsv_to_rgb(h,1,1)
    color(c)
    h += 0.004
    fd(i)
    rt(30.5)
    rt(75)
    fd(100)
    rt(120)
hideturtle()
done()