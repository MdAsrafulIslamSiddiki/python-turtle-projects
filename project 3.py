from turtle import *
import colorsys

bgcolor('black')
speed(20)
h=0.4

for i in range(140):
    c=colorsys.hsv_to_rgb(h,1,1)
    h+=0.005
    pensize(2)
    color(c)
    fillcolor(c)
    lt(70)
    begin_fill()
    fd(i*0.005)
    circle(i*0.2)
    end_fill()
    rt(92)
    fd(i*0.1)
    circle(i/2,70)
    bk(-i)

done()