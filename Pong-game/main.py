from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
from scoreBoard import ScoreBoard
import time
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

screen = Screen()
screen.bgcolor("black")#background color
screen.setup(width= SCREEN_WIDTH, height= SCREEN_HEIGHT)
screen.title("Pong")
screen.tracer(0)

r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()
scoreboard = ScoreBoard()




screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

game_is_on = True
while game_is_on:
    #time.sleep(0.01)
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()


    #collision with wall
    if ball.ycor() > SCREEN_HEIGHT/2 -10 or ball.ycor() < SCREEN_HEIGHT/-2 +10:
        #needs to bounce
        ball.bounce_y()

    #detect collision with paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() > 330 or ball.distance(l_paddle) < 50 and ball.xcor() <-330:
        print("contact")
        ball.bounce_x()

    #Detect R paddle misses
    if ball.xcor() > SCREEN_WIDTH/2 - SCREEN_WIDTH/40:
        ball.reset_position()
        scoreboard.l_point()


    # Detect L paddle misses
    if ball.xcor() < (-1)*SCREEN_WIDTH/2 + SCREEN_WIDTH/40:
        ball.reset_position()
        scoreboard.r_point()
        print("xx")

screen.exitonclick()