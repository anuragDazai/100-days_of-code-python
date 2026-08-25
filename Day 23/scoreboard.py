from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def  __init__(self):
        super().__init__()
        self.penup()
        self.score = 0
        self.hideturtle()
        self.goto(-200, 250)
        self.write(f"Score: {self.score} ", align = "center", font = FONT)


    def score_update(self):
        self.clear()
        self.score += 1
        self.write(f"Score: {self.score} ", align = "center", font = FONT)

    def gameover(self):
        self.goto(0, 0)
        self.write("GAME OVER", align = "center", font = FONT)
        

