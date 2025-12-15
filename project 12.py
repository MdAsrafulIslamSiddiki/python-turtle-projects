from turtle import *
import colorsys
bgcolor('#000')
tracer(50)
pensize(3)
h=0.3
for i in range(500):
    color(colorsys.hsv_to_rgb(h,1,1))
    h += 0.005
    rt(20)
    for j in range(5):
        fd(i)
        rt(100)
        rt(50)
    rt(118)
done()