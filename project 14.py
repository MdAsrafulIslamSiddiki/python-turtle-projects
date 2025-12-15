from turtle import *
import colorsys
bgcolor('#000')
tracer(3)
pensize(4)
h=0.3
for i in range(200):
    c=colorsys.hsv_to_rgb(h,1,1)
    color(c)
    h += 0.005
    rt(30)
    for j in range(4):
        fd(i)
        rt(40)
        rt(40)
    rt(50)
hideturtle()
done()