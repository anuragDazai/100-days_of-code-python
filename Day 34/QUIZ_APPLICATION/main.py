from question_model import Question
from data import getQuestions
from quiz_brain import QuizBrain
from ui import QuizInterface  # Assuming your script is named ui.py

question_bank = []
for question in getQuestions().get_questions():
    question_text = question["question"]
    question_answer = question["correct_answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)

# Create the backend engine with the list here
quiz = QuizBrain(question_bank)

# Pass the configured instance directly into the interface boundary
quiz_ui = QuizInterface(quiz)