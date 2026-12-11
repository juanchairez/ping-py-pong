from turtle import Turtle

class Panel(Turtle):
    def __init__(self):
        super().__init__(shape = 'square')
        self.pencolor('white')
        self.color('white')
        self.ht()
        self.pensize(10)
        self.teleport(400,300)
        self.goto(400,-300)
        self.goto(-400,-300)
        self.goto(-400,300)
        self.goto(400, 300)

        self.teleport(0, -300)
        self.seth(90)
        self.penup()

        for _ in range(15):
            self.fd(20)
            self.stamp()
            self.fd(20)

