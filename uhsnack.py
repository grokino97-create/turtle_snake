import turtle
import time
import random

delay = 0.2
points = 0
highscore = 0
border = 290
target = 100
wn = turtle.Screen()
wn.bgcolor("black")
wn.setup(width= 600, height= 600)
wn.tracer(0)

# player head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "stop"

text = turtle.Turtle()
text.speed(0)
text.color("white")
head.shape("square")
text.hideturtle()
text.penup()
text.goto(0,255)
text.write("score = 0  highscore = 0 ", align="center", font = ("Arial",32,"normal"))


# raw movement
def move():
    bSpeed = 20
    y = head.ycor()
    x = head.xcor()
    if head.direction == "up":
        head.sety(y + bSpeed)
    if head.direction == "down":
        head.sety(y - bSpeed)
    if head.direction == "right":
        head.setx(x + bSpeed)
    if head.direction == "left":
        head.setx(x - bSpeed)

# movement functions
def go_up():
    if head.direction != "down":
        head.direction = "up"
def go_down():
    if head.direction != "up":
        head.direction = "down"
def go_right():
    if head.direction != "left":
        head.direction = "right"
def go_left():
    if head.direction != "right":
        head.direction = "left"

# key bindings
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_right, "d")
wn.onkeypress(go_left, "a")

# food (bite)
bite = turtle.Turtle()
bite.speed(0)
bite.shape("circle")
bite.color("yellow")
bite.penup()
bite.goto(111, 0)

#delay powerup
power = turtle.Turtle()
power.shape("triangle")
power.color("red")
power.penup()
power.goto(800, 0)
power.direction = "stop"


#close shave powerup
power_2 = turtle.Turtle()
power_2.shape("square")
power_2.color("blue")
power_2.penup()
power_2.goto(900, 0)
power_2.direction = "stop"

#upsize window
power_3 = turtle.Turtle()
power_3.shape("square")
power_3.color("brown")
power_3.penup()
power_3.goto(900, 0)
power_3.direction = "stop"

segments = []
power_ups = [power,power,power,power_3,power_2,power_2,power_2]

# game loop
while True:
    wn.update()

    if head.distance(power) < 20:
        power.goto(800,0)
        delay += .1

    if head.distance(power_2) < 20:
        power_2.goto(900,0)
        for _ in range(min(6, len(segments))):
            seg = segments.pop()  # Remove last segment
            seg.hideturtle() 

    if head.distance(power_3) < 20:
        power_3.goto(800,0)
        border = 335
        wn.setup(width= 700, height= 700)

        
        
    
    # check collision with food
    if head.distance(bite) < 20:
        # move bite to random spot
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        bite.goto(x, y)
        if delay > .05:
            delay -= 0.01
            print(delay)
        
       
    
 
        # update points
        points += 10
        if highscore < points:
            highscore = points
        text.clear()
        text.write("score {}  highscore {}".format(points,highscore), align = "center", font = ("Arial",32,"normal"))



        if points == target:
            target += 120
            chosen_power = random.choice(power_ups)
            chosen_power.goto(0, 0)
            
            

    

    
   
          
           


        # add a segment
        segment = turtle.Turtle()
        segment.speed(0)
        segment.shape("square")
        segment.color("dark green")
        segment.penup()
        segments.append(segment)

    if head.xcor() > border or head.xcor() < -border or head.ycor() > border or head.ycor() < -border:
        time.sleep(1);
        head.goto(0,0)
        head.direction = "stop"
        for segment in segments:
            segment.hideturtle()
        segments.clear()

        points = 0
        text.clear()
        text.write("score {}  highscore {}".format(points,highscore), align = "center", font = ("Arial",32,"normal"))
        delay = 0.2
    

    # move segments
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)

    # move the first segment to head
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1);
            head.goto(0,0)
            head.direction = "stop"
            for segment in segments:
                  segment.hideturtle()
            segments.clear()
            points = 0
            text.clear()
            text.write("score {}  highscore {}".format(points,highscore), align = "center", font = ("Arial",32,"normal"))
            delay = 0.2
            
    time.sleep(delay)

wn.mainloop()
