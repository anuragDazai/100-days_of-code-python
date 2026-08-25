from tkinter import *
import pandas as pd
import random

BACKGROUND_COLOR = "#B1DDC6"


class FlashCardApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Flash Cards Application")
        self.window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

        # Load data
        self.raw_data = pd.read_csv("Day 31/data/french_words.csv")
        self.words = self.raw_data.to_dict(orient="records")
        self.current_card = {}
        self.guessed_cards = []

        # ------------------- UI SETUP ------------------- #
        self.canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
        self.canvas.grid(row=0, column=0, columnspan=2)

        self.card_front = PhotoImage(file="Day 31/images/card_front.png")
        self.card_back = PhotoImage(file="Day 31/images/card_back.png")
        self.bg_image = self.canvas.create_image(400, 263, image=self.card_front)

        self.language_text = self.canvas.create_text(400, 150, text="", font=("Arial", 40, "italic"))
        self.word_text = self.canvas.create_text(400, 263, text="", font=("Arial", 60, "bold"))

        # Buttons
        wrong_img = PhotoImage(file="Day 31/images/wrong.png")
        right_img = PhotoImage(file="Day 31/images/right.png")

        self.wrong_button = Button(image=wrong_img, highlightthickness=0, relief="flat", borderwidth=0, command=self.next_card)
        self.right_button = Button(image=right_img, highlightthickness=0, relief="flat", borderwidth=0, command=self.mark_as_known)
        self.wrong_button.grid(row=1, column=0)
        self.right_button.grid(row=1, column=1)

        # Keep reference to avoid garbage collection
        self.wrong_button.image = wrong_img
        self.right_button.image = right_img

        # Start first card
        self.flip_timer = None
        self.next_card()

    # ------------------- LOGIC ------------------- #
    def next_card(self):
        if self.flip_timer:
            self.window.after_cancel(self.flip_timer)

        self.current_card = random.choice(self.words)
        while self.current_card in self.guessed_cards:
            self.current_card = random.choice(self.words)

        self.canvas.itemconfig(self.bg_image, image=self.card_front)
        self.canvas.itemconfig(self.language_text, text="French", fill="black")
        self.canvas.itemconfig(self.word_text, text=self.current_card["French"], fill="black")
        self.disable_buttons()

        # Flip card after 3 sec
        self.flip_timer = self.window.after(3000, self.flip_card)

    def flip_card(self):
        self.canvas.itemconfig(self.bg_image, image=self.card_back)
        self.canvas.itemconfig(self.language_text, text="English", fill="white")
        self.canvas.itemconfig(self.word_text, text=self.current_card["English"], fill="white")
        self.enable_buttons()

    def mark_as_known(self):
        self.guessed_cards.append(self.current_card)
        self.next_card()
    
    def none(self):
        pass
        
    def disable_buttons(self):
        self.right_button.config(command=self.none)
        self.wrong_button.config(command=self.none)

    def enable_buttons(self):
        self.right_button.config(command=self.mark_as_known)
        self.wrong_button.config(command=self.next_card)


# ------------------- DRIVER CODE ------------------- #
if __name__ == "__main__":
    window = Tk()
    app = FlashCardApp(window)
    window.mainloop()
