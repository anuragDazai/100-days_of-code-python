from tkinter import *
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"                 # Color for short break label
RED = "#e7305b"                  # Color for long break label
GREEN = "#9bdeac"                # Color for work session label and ticks
YELLOW = "#f7f5dd"               # Background color for UI
FONT_NAME = "Courier"            # Font used throughout the app
WORK_MIN = 25                    # Duration of work session (25 min is standard Pomodoro)
SHORT_BREAK_MIN = 5              # Duration of short break
LONG_BREAK_MIN = 20              # Duration of long break

reps = 0                         # Repetition counter for tracking sessions
timer_job = None                 # Holds reference to the .after() method so we can cancel it

# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    """
    Resets the timer to its initial state:
    - Cancels any running timer with window.after_cancel()
    - Resets the reps counter
    - Sets the timer display back to default (01:00 for demo; 25:00 for real)
    - Resets the UI label to "Timer"
    - Clears the tick marks
    """
    global reps, timer_job
    if timer_job is not None:
        window.after_cancel(timer_job)  # Cancels the scheduled callback
    reps = 0
    canvas.itemconfig(timer_text, text="01:00")  # Reset text (use 25:00 for real use)
    timer_label.config(text="Timer", fg=GREEN)
    tick_label.config(text="")  # Clear tick marks

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    """
    Determines what type of session to start based on the value of `reps`:
    - 1st, 3rd, 5th, 7th => Work sessions
    - 2nd, 4th, 6th      => Short breaks
    - 8th                => Long break
    It then calls `timer_clock()` with the correct duration.
    """
    global reps
    reps += 1  # Increase session count every time timer starts

    if reps % 8 == 0:
        timer_label.config(text="Break", fg=RED)
        timer_clock(LONG_BREAK_MIN * 60)
    elif reps % 2 == 0:
        timer_label.config(text="Break", fg=PINK)
        timer_clock(SHORT_BREAK_MIN * 60)
    else:
        timer_label.config(text="Work", fg=GREEN)
        timer_clock(WORK_MIN * 60)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def timer_clock(count):
    """
    Manages the countdown logic:
    - Displays time in MM:SS format
    - Calls itself recursively every second using `window.after()`
    - When countdown ends, it triggers the next session via `start_timer()`
    - Updates tick marks for completed work sessions
    """
    global timer_job
    count_min = math.floor(count / 60)
    count_sec = count % 60

    # Ensures seconds always display as 2 digits (e.g., 5 becomes "05")
    if count_sec < 10:
        count_sec = f"0{count_sec}"
    else:
        count_sec = f"{count_sec}"

    # Update the canvas timer display
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")

    if count > 0:
        # Schedules `timer_clock` to be called again after 1000ms (1 sec)
        timer_job = window.after(1000, timer_clock, count - 1)
    else:
        # Once countdown finishes, move to next session
        start_timer()
        work_sessions = math.floor(reps / 2)
        marks = "✔" * work_sessions
        tick_label.config(text=marks)  # Add a checkmark for each completed work session

# ---------------------------- UI SETUP ------------------------------- #

# Create main application window
window = Tk()
window.title("Pomodoro Clock")

# `.config()` sets padding (internal window space) and background color
window.config(padx=100, pady=100, bg=YELLOW)

# Label that shows "Timer", "Work", or "Break" based on current session
timer_label = Label(
    text="Timer",
    font=(FONT_NAME, 40, "bold"),
    fg=GREEN,
    bg=YELLOW
)
timer_label.grid(row=1, column=2)

# Canvas is used to display an image (tomato) and overlay timer text
canvas = Canvas(
    width=200,
    height=224,
    bg=YELLOW,
    highlightthickness=0  # Removes the default canvas border
)

# Load and place the tomato image
tomato_pic = PhotoImage(file="Day 28/tomato.png")  # Update the path as needed
canvas.create_image(100, 112, image=tomato_pic)  # Center image in canvas

# Timer text overlayed on the canvas
timer_text = canvas.create_text(
    100, 130,
    text="01:00",  # Initial time display (change to 25:00 for full Pomodoro)
    fill="white",
    font=(FONT_NAME, 35, "bold")
)
canvas.grid(row=2, column=2)

# Label for tick marks (✔) that indicate completed work sessions
tick_label = Label(
    text="",
    font=(FONT_NAME, 30, "bold"),
    fg=GREEN,
    bg=YELLOW
)
tick_label.grid(row=3, column=2)

# Start button that triggers the timer
start_button = Button(
    text="Start",
    command=start_timer,
    padx=2,
    pady=2
)
start_button.grid(row=4, column=1)

# Reset button that resets the entire timer state
reset_button = Button(
    text="Reset",
    command=reset_timer,
    padx=2,
    pady=2
)
reset_button.grid(row=4, column=3)

# Starts the Tkinter event loop — keeps the GUI running
window.mainloop()