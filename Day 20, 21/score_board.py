from turtle import Turtle

ALINGMENT = "center"
FONT = ('Courier', 15, 'normal')

class ScoreBoard(Turtle):  # Create a class for the high score board that inherits from the Turtle module.
    def __init__(self):
        super().__init__()
        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(0, 270)
        self.score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.write(f"HighScore: {self.score}",  align=ALINGMENT, font= FONT) # it just  writes the new  high score to it, nothing else

    def game_over(self):                               # this method should be called after the game has ended as it will then write that the game is ended
        self.goto(0, 0)
        self.write("GAME OVER", align=ALINGMENT, font= FONT)        # This method writes the text GAME OVER 
        # so the single instance we've created of a turtle will jut write everything, just use goto function
 

    def increase_score(self):  
        self.clear()                      # clearing the scoreboard so we can write a new high score on it!
        self.score += 1                            # this method increases the score that is already on the screen by 1!
        self.update_scoreboard()      # wer are updating out score board with a new valur of score  + 1 , which was initialized to 0 in our __init__ methid earlier!

