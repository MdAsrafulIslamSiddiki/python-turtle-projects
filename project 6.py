from turtle import *
import math
bgcolor('black')
speed(5000)
def heart1(n):
    return 15*math.sin(n)**3
def heart2(n):
    return 12*math.cos(n)-5*\
            math.cos(2*n)-2*\
            math.cos(3*n)-\
            math.cos(4*n)
for i in range(6000):
    goto(heart1(i)*20,heart2(i)*20)
    for j in range(5):
        color('#f76487')
    goto(0,0)
done()