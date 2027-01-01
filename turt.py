import turtle
import math

TurR = turtle.Turtle()
TurR.speed(0)
TurL = turtle.Turtle()
TurL.speed(0)
TurL.left(180)
Elena = 80
a = 0
rot = 0
den = 0.1
ao = 0
an = 0
d = turtle.Turtle()
d.speed(0)
ox = [1,0]
x = 0

def len (a):
    return (a[0]**2+a[1]**2)**0.5

def alpha(a,b):
    lna = len(a)
    lnb = len(b)
    alp = math.acos((a[0]*b[0]+a[1]*b[1])/(lna*lnb))
    return (alp*180)/math.pi


def f (a):
    return math.cos(a)



def sgn(x):
    if x > 0:
        return(1)
    if x == 0:
        return(0)
    if x < 0:
        return(-1)

for i in range(4):
    for i in range(30):
        d.forward(Elena)
        d.left(90)
        d.forward(5)
        d.backward(10)
        d.forward(5)
        d.right(90)
    d.goto(0,0)
    d.left(90)

for i in range(0,100):
    cur = [x,f(x)]
    next = [x + den, f(x+den)]
    dif = [next[0]-cur[0], next[1]-cur[1]]
    x += den
    dist = len(dif)
    alp = alpha(dif,ox) * sgn(dif[1])
    TurR.left(alp)
    TurR.forward(dist*Elena)
    TurR.right(alp)
x = 0
for i in range(0,100):
    cur = [x,f(x)]
    next = [x + den, f(x+den)]
    dif = [next[0]-cur[0], next[1]-cur[1]]
    x -= den
    dist = len(dif)
    alp = alpha(dif,ox) * sgn(dif[1])
    TurL.left(alp)
    TurL.forward(dist*Elena)
    TurL.right(alp)




turtle.done()