class QuizBrain:
    def __init__(self, q_list):
        self.question_number = 0 # here we are initializing all the questions 0 question number
        self.question_list = q_list
        self.score = 0  # Initialize score to 0
        # print(self.question_list)
    def next_question(self):
        current_question = self.question_list[self.question_number] # it is first element(question) of the question list saved as current_question as we are getting the first question as question_number is 0 and then when we are done with first question we will increment the question_number by 1
        self.question_number += 1 # here we are incrementing the question_number by 1 so that next time we can get the next question
        user_answer =  input(f"Q {self.question_number }: {current_question.text} (True/False): ")
        self.check_answer(user_answer, current_question.answer)

    def still_has_questions(self): # it returns True if there are still questions left in the question list
        return self.question_number < len(self.question_list)
    
    def check_answer(self, user_answer, correct_answer):
        if user_answer.lower() == correct_answer.lower():
            print("You got it right!")
            self.score += 1  # Increment score if the answer is correct
        else:
            print("That's wrong.")
        print(f"The correct answer was: {correct_answer}")
        print(f"Your current score is: {self.score}/{self.question_number}\n")