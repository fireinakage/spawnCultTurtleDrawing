from turtle import *

drawingTurt = Turtle()
drawingTurt.hideturtle()
otherTurt = Turtle()
otherTurt.hideturtle()
bgcolor("black")
tracer(0)

def drawSpawn():
    drawingTurt.penup()
    drawingTurt.goto(0, -57.3) 
    drawingTurt.setheading(0)
    drawingTurt.pendown()
    drawingTurt.fillcolor("white")
    drawingTurt.begin_fill()
    drawCircle(1, 1, 0) 
    drawingTurt.end_fill()
    drawingTurt.begin_fill()
    
    num_branches = 8
    spawn_distance = 60
    
    for i in range(num_branches):
        drawingTurt.penup()
        drawingTurt.goto(0, 0)
        
        angle = i * (360 / num_branches)
        drawingTurt.setheading(angle)
        
        drawingTurt.forward(spawn_distance) 
        
        drawingTurt.setheading(angle + 270)
        
        drawingTurt.pendown()
        drawSpawnBranch()
    drawingTurt.end_fill()

    otherTurt.goto(0, 25)
    drawCircle2(0.5, 1)

def drawSpawnBranch():
    drawCircle(0.2, 0.4, 0)
    drawCircle(0.3, 0.23, 1)
    drawCircle(0.2, 0.25, 0)
    # REVERSE 180
    drawingTurt.right(175)
    drawCircle(0.29, 0.2, 1)
    drawCircle(0.29, 0.52, 0)
    drawCircle(0.12, 0.60, 0)
    # REVERSE 180
    drawingTurt.right(175)
    drawCircle(0.21, 0.27, 1)
    drawCircle(0.27, 0.2, 0)
    drawCircle(0.87, 0.04, 0)
    drawCircle(0.27, 0.3, 1)
    drawingTurt.right(175)
    drawCircle(0.21, 0.37, 0)
    drawCircle(0.37, 0.08, 1)
    drawCircle(0.95, 0.23, 1)
    drawingTurt.right(175)
    drawCircle(0.09, 0.35, 0)
    drawCircle(0.08, 0.23, 0)
    drawCircle(0.41, 0.22, 0)


def drawCircle(size, arcAngle, direction):
    for i in range(int(360 * arcAngle)):
        drawingTurt.forward(size)
        if direction == 1:
            drawingTurt.right(1)
        elif direction == 0:
            drawingTurt.left(1)

def drawCircle2(size, arcAngle):
    otherTurt.fillcolor("black")
    otherTurt.begin_fill()
    for i in range(int(360 * arcAngle)):
        otherTurt.forward(size)
        otherTurt.right(1)
    otherTurt.end_fill()



drawSpawn()
update()
mainloop()
