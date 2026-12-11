import time
from turtle import Screen
from ball import Ball
from paddle import Paddle
from scoreboard import Scoreboard
from panel import Panel

screen = Screen()
screen.bgcolor('black')
screen.setup(width = 800, height = 600)
screen.title('Pong')
screen.tracer(0)
screen.listen()

r_paddle = Paddle((350,0))
l_paddle = Paddle((-350,0))
ball = Ball()
scoreboard = Scoreboard()
panel = Panel()

screen.onkeypress(r_paddle.go_up, "Up")
screen.onkeypress(r_paddle.go_down, "Down")
screen.onkeypress(l_paddle.go_up, "w")
screen.onkeypress(l_paddle.go_down, "s")

game_on = True

while game_on:

    time.sleep(ball.move_speed)
    screen.update()

    #Detect collision with paddle
    if ball.xcor() >= 335 and r_paddle.distance(ball) < 50:
        ball.bounce()

    if ball.xcor() <= -335 and l_paddle.distance(ball) < 50:
        ball.bounce()

    ball.move()

    #Detect R paddle misses
    if ball.xcor() >= 380:
        ball.restart('left')
        scoreboard.l_point()

    #Detect L paddle misses
    if ball.xcor() <= -380:
        ball.restart('right')
        scoreboard.r_point()

screen.exitonclick()