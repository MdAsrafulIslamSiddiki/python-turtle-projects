from turtle import *
import colorsys

bgcolor('black')
speed(0)
color('green')
for i in range(60):
    fd(i)
    rt(20)
    lt(80)
    circle(150)
    fd(40)
done()