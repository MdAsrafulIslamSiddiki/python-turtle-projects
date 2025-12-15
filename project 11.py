from turtle import *
import colorsys

bgcolor('#000')
tracer(4)
pensize(2)
h=0.3
for i in range(700):
    c=colorsys.hsv_to_rgb(h,1,1)
    color(c)
    h += 0.005
    fd(i)
    lt(500)
    lt(50)
done()