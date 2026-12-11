from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, coordinates : tuple[float, float]):
        super().__init__()
        self.shape('square')
        self.color('white')
        self.penup()
        self.seth(90)
        self.shapesize(1,5,1)
        self.goto(coordinates)

    def go_up(self):
        if self.ycor() < 240:
            self.fd(20)

    def go_down(self):
        if self.ycor() > -240:
            self.bk(20)
