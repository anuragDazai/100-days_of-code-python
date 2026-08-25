from tkinter import *
from tkinter import messagebox
from password_generator import *
from random import choice, shuffle, randint
import pyperclip




# ---------------------------- PASSWORD GENERATOR ------------------------------- #

# password generator project.
#Password Generator Project

def generate_password():
  entry_password.delete(0, END)
  letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
  numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
  symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

  password_list = []
  password_list += [choice(letters) for _ in range(randint(8, 10))]
  password_list += [choice(symbols) for _ in range(randint(2, 4))]
  password_list += [choice(numbers) for _ in range(randint(2, 4))]
#   print(password_list)
  shuffle(password_list)
  password = "".join(password_list)
  entry_password.insert(0,password)



# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_file():

    website_value = entry_website.get() # if we call this with the entry it'll say empty as before adding anyting in the entry it'll be executed.
    email_value = entry_email.get()
    password_value = entry_password.get()

    if len(website_value) == 0 or len(password_value) == 0:
        messagebox.showwarning(title="Warning", message="You've left empty the fields please consider to fill the values!")
    else:
        is_okay = messagebox.askokcancel(title=website_value, message=f"The details of your entry:\n Email: {email_value}\n Password: {password_value} \n Is it okay to save your credientials ?")

        if is_okay: # is okay then returns true
            with open("Day 29\\Data.txt", "a") as file:
                file.write(f"{website_value} | {email_value} | {password_value}\n")
            entry_website.delete(0, END)
            # entry_email.delete(0, END)
            entry_password.delete(0, END)
        pyperclip.copy(password)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

# ---------------------------- LOGO ------------------------------- #
canvas = Canvas(height=200, width=200)
lock_image = PhotoImage(file='Day 29\\logo.png')
canvas.create_image(100, 100, image=lock_image)
canvas.grid(row=0, column=1)

# ---------------------------- LABELS ------------------------------- #
website_label = Label(text="Website:", font=("Calibri", 12))
website_label.grid(row=1, column=0)  # align right

email_label = Label(text="Email/Username:", font=("Calibri", 12))
email_label.grid(row=2, column=0)

password_label = Label(text="Password:", font=("Calibri", 12))
password_label.grid(row=3, column=0)

# ---------------------------- ENTRIES ------------------------------- #
entry_website = Entry(width=35)
entry_website.grid(row=1, column=1, columnspan=2)
entry_website.focus()

entry_email = Entry(width=35)
entry_email.grid(row=2, column=1, columnspan=2)
entry_email.insert(0,"mymail@gmail.com")

entry_password = Entry(width=22)
entry_password.grid(row=3, column=1)

# ---------------------------- BUTTONS ------------------------------- #
button_generate = Button(text="Generate", width=10, command=generate_password)
button_generate.grid(row=3, column=2)

add_button = Button(text="Add", width=30, command=save_file)
add_button.grid(row=4, column=1, columnspan=2)

window.mainloop()