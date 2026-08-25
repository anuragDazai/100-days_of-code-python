from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []
for question in question_data:
    # print(question)
    question_text = question["question"]
    question_answer = question["correct_answer"]
    new_question = Question(question_text, question_answer)  # here we are storing the questions from the data file and creating Question objects individually
    question_bank.append(new_question)
#print(question_bank[0].text)  # Example to print the text of the first question

quiz = QuizBrain(question_bank)  # Create an instance of QuizBrain with the question bank
quiz.next_question()  # Call the next_question method to get the first question 

while quiz.still_has_questions()   :  # Loop until there are no more questions
    correct = question_bank[quiz.question_number - 1].answer  # Print the current question for debugging
    quiz.next_question()  # Get the next question
    if not quiz.still_has_questions() :  # Check if there are still questions left
        print("You've completed the quiz!")
        break  # Exit the loop if no more questions are available

print("Your Quiz is over.")
print(f"Your final score is: {quiz.score}/{quiz.question_number}\n")  # Print the final score