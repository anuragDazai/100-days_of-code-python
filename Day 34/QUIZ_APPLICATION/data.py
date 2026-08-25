import requests


class getQuestions:
    def __init__(self):
        self.url = "https://opentdb.com/api.php?amount=50&difficulty=easy&type=boolean"
        
    def get_questions(self):
        response = requests.get(self.url)
        response.raise_for_status()
        data = response.json()
        question_data = data["results"]
        return question_data
    


