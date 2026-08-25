"""
Password Manager with JSON storage and Tkinter UI

Key ideas:
- JSON is a text format that stores key-value data; in Python, json.load turns JSON into dict/list/etc.,
  and json.dump turns Python objects back into JSON text for files [attached_file:1].
- Use json.load/json.dump with files; use json.loads/json.dumps with strings [attached_file:1].
- Update-on-write pattern: read the existing JSON dict, update it with the new website entry, then write it back [attached_file:1].
"""

from tkinter import Tk, Canvas, PhotoImage, Label, Entry, Button, END, messagebox  # GUI toolkit [attached_file:2]
from random import choice, randint, shuffle  # random password components [attached_file:4]
import pyperclip  # copy generated password to clipboard [attached_file:4]
import json  # built-in JSON module for (de)serialization [attached_file:1]


data_path = "Day 30/data.json"  # use forward slash or raw strings to avoid backslash escapes on Windows [attached_file:1]

# ---------------------------- INFORMATION SEARCH ------------------------------- #

def search_website():
    with open(data_path, "r", encoding="utf-8") as data_file:
            data = json.load(data_file) # returns a dictionary from a JSON file [attached_file:1]
            search_key = data.get(website_entry.get().upper().strip())
            if search_key:
                messagebox.showinfo(title="Search Result", message=f"Email: {search_key['email']}\nPassword: {search_key['password']}")
                website_entry.delete(0, END)
            else:
                messagebox.showinfo(title="Search Result", message="No details for the website exists.")


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    """
    Create a random password by sampling letters, symbols, and digits.
    - Choose random counts for each type.
    - Shuffle to avoid predictable grouping.
    - Insert into the password entry and copy to clipboard for convenience.
    """
    letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")  # characters to sample [attached_file:4]
    numbers = list("0123456789")  # digits [attached_file:4]
    symbols = list("!#$%&()*+")  # chosen symbol set [attached_file:4]

    # Randomly choose how many of each component to include
    password_letters = [choice(letters) for _ in range(randint(8, 10))]  # letters chunk [attached_file:4]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]   # symbols chunk [attached_file:4]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]   # numbers chunk [attached_file:4]

    # Combine and shuffle to distribute characters
    password_list = password_letters + password_symbols + password_numbers  # combine parts [attached_file:4]
    shuffle(password_list)  # in-place shuffle for randomness in order [attached_file:4]

    # Final password text
    password = "".join(password_list)  # join list to string [attached_file:4]

    # Put into UI and copy to clipboard
    password_entry.delete(0, END)  # clear previous content before inserting [attached_file:4]
    password_entry.insert(0, password)  # show in UI [attached_file:4]
    pyperclip.copy(password)  # copy for easy pasting into websites [attached_file:4]


# ---------------------------- SAVE PASSWORD ----------------------------------- #
def save():
    """
    Save the website/email/password triple into a JSON file on disk.

    Steps:
    1) Read values from the UI entries.
    2) Validate required fields (website, password) to avoid empty records.
    3) Load existing JSON data from file (data.json) into a Python dict with json.load.
       - If the file doesn't exist or is empty/invalid, start from an empty dict.
    4) Update the dict with a new nested mapping: {website: {"email": ..., "password": ...}}
       - Using dict.update merges the old data with the new website block [attached_file:1].
    5) Write the updated dict back out with json.dump, using indent=2 for readability [attached_file:1].
    6) Clear relevant UI fields to provide feedback that saving completed.

    Notes on JSON:
    - json.load(file) reads the entire JSON text and returns Python types (dict/list/str/int/float/None) [attached_file:1].
    - json.dump(obj, file, indent=2, ensure_ascii=False) writes pretty, UTF-8-friendly JSON [attached_file:1].
    """
    website = website_entry.get().strip().upper()  # key for nested record [attached_file:1]
    email = email_entry.get().strip()      # stored as a field [attached_file:1]
    password = password_entry.get().strip()  # stored as a field [attached_file:1]

    # The new "row" to add under the website key
    new_entry = {
        website: {
            "email": email,
            "password": password,
        }
    }  # standard nested mapping: website -> record [attached_file:1]

    # Basic validation to avoid incomplete records
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Please fill out Website and Password.")  # UI feedback [attached_file:2]
        return  # abort save if invalid [attached_file:2]

    

    # 3) Load or initialize data dictionary
    try:
        with open(data_path, "r", encoding="utf-8") as data_file:
            data = json.load(data_file)  # parse file JSON -> dict [attached_file:1]
            if not isinstance(data, dict):
                # If the JSON doesn't start as an object, normalize to dict
                data = {}  # ensure we can .update(...) below [attached_file:1]
    except FileNotFoundError:
        data = {}  # first run: no file yet, start empty [attached_file:1]
    except json.JSONDecodeError:
        # Corrupt or empty file: reset to a new dict; in real apps, consider backing up the bad file
        data = {}  # recover gracefully [attached_file:1]

    # 4) Merge the new entry; overwrites same-website entry if exists
    data.update(new_entry)  # dict.update merges by keys; JSON maps are Python dicts after load [attached_file:1]

    # 5) Write back to disk in a human-readable, UTF-8 form
    with open(data_path, "w", encoding="utf-8") as data_file:
        json.dump(data, data_file, indent=2, ensure_ascii=False)  # pretty JSON with Unicode kept intact [attached_file:1]

    # 6) Clear specific fields after successful save
    website_entry.delete(0, END)  # ready for next item [attached_file:2]
    password_entry.delete(0, END)  # encourage generating a fresh password [attached_file:2]


# ---------------------------- UI SETUP ---------------------------------------- #
# Tkinter window manages the event loop for the GUI.
window = Tk()  # root window [attached_file:2]
window.title("Password Manager")  # title bar text [attached_file:2]
window.config(padx=50, pady=50)  # padding around the UI grid [attached_file:2]

# Canvas to hold a logo image (optional aesthetic)
canvas = Canvas(height=200, width=200)  # drawing area for images/shapes [attached_file:2]
logo_img = PhotoImage(file="Day 30/password_manager_improvements/logo.png")  # load PNG [attached_file:2]
canvas.create_image(100, 100, image=logo_img)  # center at (100,100) [attached_file:2]
canvas.grid(row=0, column=1)  # place in grid [attached_file:2]

# Labels: static text descriptors
website_label = Label(text="Website:")  # left column label [attached_file:2]
website_label.grid(row=1, column=0)  # grid placement [attached_file:2]
email_label = Label(text="Email/Username:")
email_label.grid(row=2, column=0)
password_label = Label(text="Password:")
password_label.grid(row=3, column=0)

# Entries: user input fields
website_entry = Entry(width=35)  # allow long site names [attached_file:2]
website_entry.grid(row=1, column=1, columnspan=1)  # span two columns for readability [attached_file:2]
website_entry.focus()  # put cursor here by default [attached_file:2]

email_entry = Entry(width=35)  # store email/username [attached_file:2]
email_entry.grid(row=2, column=1, columnspan=2)
email_entry.insert(0, "Dazai@gmail.com")  # default email to save typing [attached_file:2]

password_entry = Entry(width=21)  # narrower so the Generate button fits next to it [attached_file:2]
password_entry.grid(row=3, column=1)

# Buttons: actions
generate_password_button = Button(text="Generate Password", command=generate_password)  # connects to function [attached_file:2]
generate_password_button.grid(row=3, column=2)

search_website = Button(text="Search", command = search_website)
search_website.grid(row=1, column=2)

add_button = Button(text="Add", width=36, command=save)  # triggers save() workflow [attached_file:2]
add_button.grid(row=4, column=1, columnspan=2)

# Start the GUI event loop; the app runs until the window is closed.
window.mainloop()  # Tkinter main loop [attached_file:2]
