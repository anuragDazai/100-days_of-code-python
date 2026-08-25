THEME_COLOR = "#375362"
import tkinter as tk
from quiz_brain import QuizBrain

class QuizInterface:
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = tk.Tk()
        self.window.title("Quizzler")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)
        
        self.score_label = tk.Label(text="Score: 0", fg="white", bg=THEME_COLOR)
        self.score_label.grid(row=0, column=1)
        
        self.canvas = tk.Canvas(self.window, width=300, height=250, bg="white")
        self.question_text = self.canvas.create_text(
            150, 125, width=280, text="Some Question Text", fill=THEME_COLOR, font=("Arial", 20, "italic")
        )
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)
        
        true_image = tk.PhotoImage(file="Day 34/QUIZ_APPLICATION/images/true.png")
        false_image = tk.PhotoImage(file="Day 34/QUIZ_APPLICATION/images/false.png")
        
        self.true_button = tk.Button(image=true_image, highlightthickness=0, command=self.true_pressed)
        self.true_button.grid(row=2, column=0)
        self.false_button = tk.Button(image=false_image, highlightthickness=0, command=self.false_pressed)
        self.false_button.grid(row=2, column=1)
        
        # Keep track of all widgets that you want to lock globally
        self.interactive_widgets = [self.true_button, self.false_button]
        
        self.get_next_question()
        self.window.mainloop()

    def true_pressed(self):
        is_correct = self.quiz.check_answer("True")
        self.give_feedback(is_correct)

    def false_pressed(self):
        is_correct = self.quiz.check_answer("False")
        self.give_feedback(is_correct)

    def toggle_interface(self, lock: bool):
        """Disables or enables all buttons to prevent spamming during the 1000ms wait."""
        new_state = "disabled" if lock else "normal"
        for widget in self.interactive_widgets:
            widget.config(state=new_state)

    def give_feedback(self, is_correct):
        # 1. Lock everything immediately so the user can't click True/False again during the wait
        self.toggle_interface(lock=True)
        
        if is_correct:
            self.canvas.config(bg="green")
            self.canvas.itemconfig(self.question_text, text="Correct!", fill="white")
        else:
            self.canvas.config(bg="red")
            self.canvas.itemconfig(self.question_text, text="Incorrect!", fill="white")
        
        self.score_label.config(text=f"Score: {self.quiz.score}")
        
        # 2. Wait 1000ms background time, then transition to the next step
        self.window.after(1000, self.transition_to_next)

    def transition_to_next(self):
        """Unlocks the interface states and moves to the next question."""
        self.toggle_interface(lock=False) # Unlock buttons
        self.get_next_question()

    def get_next_question(self):
        self.canvas.config(bg="white")
        self.canvas.itemconfig(self.question_text, fill=THEME_COLOR)
        
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.finished_quiz()
    
    def finished_quiz(self):
        self.toggle_interface(lock=True) # Permanently lock inputs at game over
        self.canvas.itemconfig(self.question_text, text="You've completed the quiz!")