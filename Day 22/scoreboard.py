from turtle import Turtle

class ScoreBoard(Turtle): 
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score =  0      # Left turtle score board
        self.r_score  = 0    # Right turtle score board
        self.update_scoreboard()
        

    def update_scoreboard(self):\
    # This method is used for updating the score board
        self.clear()
        self.goto(-100, 230)
        self.write(self.l_score, align = "center", font = ("Courier", 40))
        self.goto(100, 230)
        self.write(self.r_score, align = "center", font = ("Courier", 40))


    def l_point(self):
        self.l_score += 1
        self.update_scoreboard()

    def r_point(self):
        self.r_score += 1
        self.update_scoreboard()
