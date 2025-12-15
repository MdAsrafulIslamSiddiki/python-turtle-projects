from turtle import *
import colorsys

bgcolor('black')
tracer(100)
h=0
n=200
for i in range(2,400):
    c=colorsys.hsv_to_rgb(h,1,1)
    h += 1/n
    color(c)
    pensize(7)
    up()
    goto(0,0)
    down()
    circle(i,45)
    for j in range(2,i,10):
        circle(i/3,45)
done()