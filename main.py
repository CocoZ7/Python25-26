from myFunctions import *
from random import *
turtle.bgcolor("black")
turtle.colormode(255)
turtle.tracer(0)

    
#blue
for times in range(200):
     c=(0, 0, 255 - times)
     bob.color(c)
     jump(0,0)
     bob.circle(times*2)
     bob.forward(times*1)
     bob.left(121)

for times in range(250):
     c=(0, 0, 255 - times)
     bob.color(c)
     jump(0,0)
     bob.circle(times*2)
     bob.forward(times*1)
     bob.left(151)

#magenta 
for times in range(200):
     c=(255 - times, 0, 255 - times)
     bob.color(c)
     jump(400,400)
     bob.circle(times*1)
     bob.forward(times)
     bob.left(121)

for times in range(200):
     c=(255 - times, 0, 255 - times)
     bob.color(c)
     jump(400,400)
     bob.circle(times*1)
     bob.forward(times)
     bob.left(151)

#yellow
for times in range(200):
     c=(255 - times, 255 - times, 0)
     bob.color(c)
     jump(-400,-400)
     bob.circle(times*1)
     bob.forward(times*1)
     bob.left(121)

for times in range(200):
     c=(255 - times, 255 - times, 0)
     bob.color(c)
     jump(-400,-400)
     bob.circle(times*1)
     bob.forward(times)
     bob.left(151)

#cyan
for times in range(200):
     c=(0, 255 - times, 255 - times)
     bob.color(c)
     jump(-400,400)
     bob.circle(times*1)
     bob.forward(times*1)
     bob.left(121)

for times in range(200):
     c=(0, 255 - times, 255 - times)
     bob.color(c)
     jump(-400,400)
     bob.circle(times*1)
     bob.forward(times)
     bob.left(151)

#red
for times in range(200):
     c=(255 - times, 0, 0)
     bob.color(c)
     jump(400,-400)
     bob.circle(times*1)
     bob.forward(times*1)
     bob.left(121)

for times in range(200):
     c=(255 - times, 0, 0)
     bob.color(c)
     jump(400,-400)
     bob.circle(times*1)
     bob.forward(times)
     bob.left(151)

'''
for times in range(200):
     c=(255 - times,0 ,0)
     jump(0,0)
     bob.color(c)
     bob.circle(times*2)
     bob.forward(times*1)
     bob.left(91)
'''


'''
for times in range(20):
     jump(0,0)
     bob.color("red")
     spiral(1, 10)
     bob.left(60)
'''
