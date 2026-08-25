from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    # print(contents)
    def __init__(self):
        super().__init__()
        self.score = 0
        self.read_score()
        self.high_score = self.initial_score
        self.update_scoreboard()
        self.color("white")
        self.penup()
        self.goto(0, 260)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.high_score}", align=ALIGNMENT, font=FONT)

    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write("GAME OVER", align=ALIGNMENT, font=FONT)

    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()

    def read_score(self):
        with open("Day 24/data.txt", "r") as file:
            contents = file.read()
            self.initial_score = int(contents) # first reading the file contents and then we're setting the object's atribute of inintial_score as the content's score
            # self.high_score = self.initial_score # after reading the score from file we're setting that highscore

    def write_score(self):
        with open("Day 24/data.txt", "w") as file:
            file.write(str(self.high_score)) # writing the new highscore.

    def write_highscore(self):
        if self.score > self.initial_score:
            self.high_score = self.initial_score
            self.write_score() # automatically triggered as current score is  greater than  the highscore in file.

    def gameover(self):
        self.write_highscore() 
        self.score = 0 # resetting the current score to zero.
        self.update_scoreboard()
        


