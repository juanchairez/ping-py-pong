from turtle import Turtle
import random

angles =[45, 315, 135, 225]

class Ball(Turtle):
    def __init__(self):
        super().__init__(shape = 'circle')
        self.penup()
        self.color('white')
        self.start_position()
        self.oriented_to()
        self.move_speed = 0.0015

    def start_position(self):
        self.teleport(0,0)
        self.setheading(random.choice(angles))

    def restart(self, round_winner):
        self.move_speed = 0.0015
        self.teleport(0, 0)
        if round_winner == 'left':
            self.setheading(random.choice(angles[2:]))
        else:
            self.setheading(random.choice(angles[0:2]))

    def move(self):
        if self.ycor() >= 280:
            if self.oriented_to() == 'right':
                self.rt(90)
            else:
                self.lt(90)

        elif self.ycor() <= -280:
            if self.oriented_to() == 'right':
                self.lt(90)
            else:
                self.rt(90)

        self.fd(1)

    def oriented_to(self):
        if 270 >= self.heading() > 90:
            return 'left'
        else:
            return 'right'


    def bounce(self):

        self.move_speed *= 0.7

        if self.heading() == 45:
            self.seth(135)
        elif self.heading() == 135:
            self.seth(45)
        elif self.heading() == 225:
            self.seth(315)
        else:
            self.seth(225)



