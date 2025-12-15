from turtle import *
import colorsys

bgcolor("black")
speed(20)
h=0
for i in range(130):
    c=colorsys.hsv_to_rgb(h,1,1)
    h += .5
    color(c)
    rt(i)
    circle(150,i)
    fd(i)
    color(c)
    rt(90)
    fd(i)
hideturtle()
done()