import turtle
import math

TurR = turtle.Turtle()
TurR.speed(0)

'''
TurL = turtle.Turtle()
TurL.speed(0)
TurL.left(180)
'''
Elena = 80
a = 0
rot = 0
den = 0.1
pden = 0.01
ao = 0
an = 0

d = turtle.Turtle()
d.speed(0)
ox = [1,0]
x = 0
phi = 0
k = True

def ODS(phi):
    try:
        r = f(phi)
    except(ZeroDivisionError):
        return False
    if not math.isfinite(r):
        return False
    return r

#Декарта
def len (a):
    return (a[0]**2+a[1]**2)**0.5

#Эта функция будет искать длину вектора в порке
def plen(a):
    return (a[0]**2+a[1]**2-2*a[0]*a[1]*math.cos(pden))**0.5

#Эта функцияя будет находить значение направления вектора в порке
def pdir(a,b):
    thetarad = (a[0] + math.atan2(b[1]*math.sin(pden), b[1]*math.cos(pden)-a[1]))
    thetadeg = thetarad*180/math.pi
    return thetadeg


#Эта функция вычисляет угол для декартовой системы координат
def alpha(a,b):
    lna = len(a)
    lnb = len(b)
    alp = math.acos((a[0]*b[0]+a[1]*b[1])/(lna*lnb))
    return (alp*180)/math.pi

#Эта функция - формула, график которой рисует черепашка
def f (x):
    return 1/x



#Сигнум для декартовой системы координат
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


i = 0
while k :
    if ODS(i) is not False:
        r0 = f(i)
        TurR.penup()
        if r0 >= 0:
            TurR.forward(r0*Elena)
        else:
            TurR.backward(-r0*Elena)
        TurR.pendown()
        TurR.left(i+180/math.pi)
        k = False
    else:
        i += pden



for i in range(0,1000):
    if ODS(phi) is not False:
        TurR.pendown()
        cur = [phi, f(phi)]
        next = [phi + pden,f(phi+pden)]
        vplen = [cur[1],next[1]]
        dif = [pdir(cur,next), plen(vplen)]
        phi += pden
        TurR.left(dif[0])
        TurR.forward(dif[1]*Elena)
        TurR.right(dif[0])
    else:
        TurR.penup()
        phi += pden






"""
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
"""



turtle.done()
